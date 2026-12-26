"""Schedule outstanding audit slots using explicit, per-student assumptions."""
from typing import Annotated
from pydantic import BaseModel, ConfigDict, Field
import z3


class Model(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)


Key = Annotated[str, Field(pattern=r"^[A-Z0-9-]{1,15}$")]
Term = Annotated[int, Field(ge=1, le=24)]
Cap = Annotated[int, Field(ge=1, le=60)]


class Rule(Model):
    offered: list[Annotated[int, Field(ge=1,le=3)]] | None = Field(None,max_length=3)
    # Each inner group is a choice. All groups must be satisfied.
    needs: list[list[Key]] | None = Field(None,max_length=52)
    choice: int = Field(0,ge=0,le=10)


class RequestPlan(Model):
    version: int
    start: Term
    caps: list[Cap | None] = Field(min_length=1,max_length=12)
    rules: dict[Key,Rule] = Field(max_length=52)
    manual: dict[Key,Term] | None = Field(None,max_length=52)
    example: bool=False


def validate(terms, courses, passed, caps, closed=()):
    """Retain every known violation even if another condition is unknown."""
    errors=[]
    seen=set(passed)
    done=set(passed)
    groups=set()

    def issue(key, reason, unknown=False):
        errors.append(dict(term=t,id=key,reason=reason,unknown=unknown))

    for t,keys in sorted(terms.items()):
        load=sum(courses[k]['credits'] for k in keys)
        cap=caps.get(t)
        if keys and cap is None:
            issue('', 'Credit limit unknown',True)
        elif keys and load>cap:
            issue('',f'{load} credits exceed the {cap}-credit limit')
        for k in keys:
            c=courses[k]
            if k in seen:
                issue(k,'Duplicate enrolment')
            seen.add(k)
            group=c.get('group')
            if group:
                if group in closed:
                    issue(k,f'{group} closed to intake')
                if group in groups:
                    issue(k,f'Only one selection in {group}')
                groups.add(group)
            if c['offered'] is None:
                issue(k,'Offering calendar unknown',True)
            elif (t-1)%3+1 not in c['offered']:
                issue(k,'Not offered this trimester')
            if c.get('conflict'):
                issue(k,'Conflicting prerequisites',True)
            elif c['needs'] is None:
                issue(k,'Prerequisites unknown',True)
            else:
                eligible=done | (set(keys)&set(c.get('concurrent',[])))
                for group in c['needs']:
                    if not eligible.intersection(group):
                        issue(k,'Requires an earlier pass in '+' or '.join(group))
        done.update(keys)
    return errors


def solve(courses, passed, caps):
    # A private context avoids sharing solver objects between request threads.
    ctx=z3.Context()
    opt=z3.Optimize(ctx=ctx)
    opt.set(timeout=2300)
    x={k:z3.Int(k,ctx) for k in courses}
    end=z3.Int('end',ctx)
    opt.add(end>=0)
    for k,c in courses.items():
        allowed=[t for t,limit in caps.items() if limit and limit>=c['credits']
                 and (t-1)%3+1 in (c['offered'] or []) and c['needs'] is not None]
        opt.add(z3.Or([x[k]==t for t in [0]+allowed]),end>=x[k])
        for group in c['needs'] or []:
            if not passed.intersection(group):
                opt.add(z3.Or([x[k]==0]+[z3.And(x[p]>0,x[p]<x[k]) for p in group if p in x]))
    for t,limit in caps.items():
        opt.add(z3.Sum([z3.If(x[k]==t,c['credits'],0) for k,c in courses.items()])<=(limit or 0))
    opt.maximize(z3.Sum([z3.If(x[k]>0,c['credits'],0) for k,c in courses.items()]))
    opt.minimize(end)
    opt.minimize(z3.Sum(list(x.values())))
    if opt.check()==z3.sat:
        m=opt.model()
        return {k:m[v].as_long() for k,v in x.items() if m[v].as_long()},False
    # Large cases may exceed the search budget. Build a feasible partial plan.
    placed={}
    for t,limit in caps.items():
        prior=passed.union(placed)
        free=limit or 0
        for k,c in courses.items():
            if (k not in placed and c['credits']<=free and (t-1)%3+1 in (c['offered'] or [])
                    and c['needs'] is not None and all(prior.intersection(g) for g in c['needs'])):
                placed[k]=t
                free-=c['credits']
    return placed,True


def build(audit, body):
    slots={r['id']:r for r in audit['slots']}
    passed={k for k,r in slots.items() if r['status']=='Completed'}
    pending=set(slots)-passed
    caps={body.start+j:v for j,v in enumerate(body.caps)}
    if max(caps)>24 or set(body.rules)-pending:
        raise ValueError('Check the planning window and remaining courses.')
    courses={}
    for k,r in slots.items():
        if k in passed:
            continue
        rule=body.rules.get(k,Rule())
        if rule.choice>=len(r['choices']) or any(not g or k in g or set(g)-slots.keys() for g in rule.needs or []):
            raise ValueError('Invalid prerequisite or elective for '+k)
        courses[k]=dict(**rule.model_dump(),credits=r['credits'],title=r['choices'][rule.choice])
    fallback=False
    if body.manual is not None:
        placed=body.manual
        if set(placed)-pending or set(placed.values())-caps.keys():
            raise ValueError('Invalid placement. Refresh the audit.')
    elif courses:
        placed,fallback=solve(courses,passed,caps)
    else:
        placed={}
    terms={t:[k for k,v in placed.items() if v==t] for t in caps}
    errors=validate(terms,courses,passed,caps)
    blocked={}
    for k,c in courses.items():
        if k in placed:
            continue
        reasons=[]
        if c['offered'] is None:
            reasons.append('Offering calendar unknown')
        elif not any((t-1)%3+1 in c['offered'] for t in caps):
            reasons.append('No offering in this window')
        if c['needs'] is None:
            reasons.append('Prerequisites unknown')
        for g in c['needs'] or []:
            if not passed.intersection(g) and not set(placed).intersection(g):
                reasons.append('Needs '+' or '.join(g))
        if not any(caps.values()):
            reasons.append('Credit limits unknown')
        elif max(v or 0 for v in caps.values())<c['credits']:
            reasons.append('Course exceeds every credit limit')
        blocked[k]=reasons or ['Unscheduled. Check earlier passes, available credits and the planning window.']
    return dict(rev=audit['revision'],catalogue=audit['version'],example=body.example,
                start=body.start,caps=body.caps,courses=courses,placed=placed,
                errors=errors,blocked=blocked,fallback=fallback,
                credits=sum(courses[k]['credits'] for k in placed))

