"""PA2 synthetic advising slice. No credentials, persistence or university access."""
from dataclasses import dataclass, replace
from decimal import Decimal, ROUND_HALF_UP
from time import perf_counter
from uuid import uuid4
import re
import httpx

MODEL = 'Qwen2.5-0.5B-Instruct Q4_K_M'
ROUTES = {'GPA': ('gpa',), 'PLAN': ('plan',), 'BOTH': ('gpa', 'plan'), 'OTHER': ()}
SYSTEM = """Classify a question about the current GPA and a submitted course plan.
Return one label only. GPA = calculate current grade point average.
PLAN = check course plan or prerequisites. BOTH = both tasks. OTHER = unrelated.
Examples:
What is my GPA? -> GPA
Проверь мой план на триместр -> PLAN
Calculate GPA and validate my study plan -> BOTH
Какой у меня GPA и можно ли взять эти предметы? -> BOTH
Write a poem -> OTHER
Можно ли записаться на эти курсы? -> PLAN
Рассчитай средний балл -> GPA
Check my prerequisites -> PLAN
Tell me the weather -> OTHER
What is the capital of France? -> OTHER
Покажи мой текущий GPA -> GPA
Can you calculate my weighted grade average? -> GPA
Посмотри мой учебный план -> PLAN
What is my GPA and is my plan valid? -> BOTH
Как посчитать взвешенный GPA? -> GPA
"""
EXAMPLES = {
    'gpa': 'Какой у меня средневзвешенный GPA?',
    'plan': 'Can you check my proposed course plan?',
    'both': 'Calculate my current GPA and check my course plan.',
    'both_ru': 'Рассчитай GPA и проверь мой учебный план.',
    'other': 'What is the weather today?',
    'english': 'What is my current GPA?',
    'russian': 'Рассчитай мой GPA',
}


@dataclass(frozen=True)
class Snapshot:
    revision: str = 'r1'
    rules: str = 'demo-v1'
    # One confirmed A, two non-core courses and a failed non-core course.
    attempts: tuple = (('A', 5, 4), ('X', 10, 3), ('Y', 5, 0), ('Z', 10, 2))
    terms: tuple = (('C', 'E'), ('B', 'D'))
    calendar: bool = True


BASE = Snapshot()
FIXTURES = {
    'P08': BASE,
    'P02': replace(BASE, terms=(('B', 'C'), ('D', 'E'))),
    'P27': replace(BASE, terms=(('B',),), rules='demo-no-calendar', calendar=False),
    'P30': replace(BASE, terms=(('E',),), rules='demo-no-calendar', calendar=False),
    'missing': replace(BASE, revision='incomplete-fixture',
                       attempts=(('A', 5, 4), ('X', None, 3), ('Y', 5, 0), ('Z', 10, 2))),
}


def local_route(question):
    # The local model sees only the question and static classification examples.
    payload = {'model': 'qwen-poc', 'temperature': 0, 'max_tokens': 8, 'seed': 42,
               'grammar': 'root ::= "GPA" | "PLAN" | "BOTH" | "OTHER"',
               'messages': [{'role': 'system', 'content': SYSTEM},
                            {'role': 'user', 'content': question}]}
    response = httpx.post('http://127.0.0.1:18783/v1/chat/completions',
                          json=payload, timeout=20, trust_env=False)
    response.raise_for_status()
    return response.json()['choices'][0]['message']['content'].strip()


def gpa(s):
    total = credits = 0
    for code, weight, grade in s.attempts:
        if weight is None or grade is None:
            return {'status': 'clarify', 'course': code,
                    'field': 'credits' if weight is None else 'grade'}
        if weight <= 0 or not 0 <= grade <= 4:
            return {'status': 'invalid_input', 'course': code}
        credits += weight
        total += weight * grade
    if not credits:
        return {'status': 'clarify', 'field': 'graded attempts'}
    value = (Decimal(total) / Decimal(credits)).quantize(Decimal('.01'), rounding=ROUND_HALF_UP)
    return {'status': 'ok', 'gpa': str(value), 'points': total, 'credits': credits,
            'source': 'demo-v1 / weighted GPA, failed attempts included'}


def plan(s):
    # Fixed PA2 subset. Courses B through E are worth five credits each.
    passed = {c for c, _, grade in s.attempts if grade is not None and grade >= 1}
    seen, errors, gaps = set(), [], []
    for term, courses in enumerate(s.terms, 1):
        if len(courses) * 5 > 10:
            errors.append(f'T{term}: more than 10 credits')
        eligible = set()
        for code in courses:
            reason = None
            if code in seen or code in passed:
                reason = 'duplicate enrolment'
            elif code == 'C' and not passed.intersection({'A', 'B'}):
                reason = 'requires A or B'
            elif code == 'D' and 'C' not in passed:
                reason = 'requires C'
            elif code == 'E' and not {'A', 'B'} <= passed:
                reason = 'requires ' + ' and '.join(sorted({'A', 'B'} - passed))
            if reason:
                errors.append(f'T{term} {code}: {reason}')
            if not s.calendar or code not in {'B','C','D','E'} or term > 2:
                gaps.append(f'T{term} {code}: offering unknown')
            elif not reason:
                eligible.add(code)
            seen.add(code)
        passed.update(eligible)
    return {'status': 'invalid' if errors else 'unresolved' if gaps else 'valid',
            'violations': errors, 'unknowns': gaps, 'source': s.rules + ' / B–E, terms 1–2'}


def advise(question, fixture='P08', fault='none', router=local_route):
    start = perf_counter()
    snap = FIXTURES[fixture]
    result = {'request_id': uuid4().hex, 'fixture': fixture, 'fault': fault,
              'revision': snap.revision, 'rules': snap.rules, 'calls': [],
              'model': MODEL if router is local_route else 'test-double', 'route': None}
    def done(status):
        result.update(status=status, elapsed_ms=round(1000 * (perf_counter()-start), 1))
        return result

    try:
        if fault == 'model':
            result['model'] = 'outage-injected'
            raise TimeoutError()
        route = router(question)
    except (httpx.HTTPError, KeyError, IndexError, ValueError, TypeError, AttributeError, TimeoutError):
        return done('model_unavailable')
    if not isinstance(route, str) or route not in ROUTES:
        return done('route_rejected')
    result['route'] = route
    # Reject mismatches. This guard can veto a proposal but cannot select a tool.
    q = question.casefold()
    mentions = set()
    if re.search(r'\bgpa\b|grade point average|средн\w* балл', q):
        mentions.add('gpa')
    if re.search(r'\bplan\b|\bплан\w*|prerequisite|пререквизит', q):
        mentions.add('plan')
    if mentions != set(ROUTES[route]):
        return done('route_mismatch')
    if route == 'OTHER':
        return done('unsupported')
    for name in ROUTES[route]:
        call = {'tool': name, 'revision': snap.revision, 'rules': snap.rules}
        try:
            if fault == name:
                raise RuntimeError('injected')
            call['output'] = {'gpa': gpa, 'plan': plan}[name](snap)
        except (RuntimeError, ArithmeticError, ValueError):
            call['output'] = {'status': 'tool_error'}
        result['calls'].append(call)
    states = {c['output']['status'] for c in result['calls']}
    if 'tool_error' in states:
        return done('partial' if len(states)>1 else 'failed')
    return done('clarify' if states.intersection({'clarify','invalid_input','unresolved'}) else 'completed')

