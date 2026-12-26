"""Credit audit of a single confirmed revision against a pinned AITU catalogue."""
import json
import re
import unicodedata
from pathlib import Path

PLAN = json.loads(Path(__file__).with_name("aitu_se.json").read_text("utf8"))


def normalize(text):
    return re.sub(r'[\W_]+', '', unicodedata.normalize("NFKC", text).casefold())


def audit(grades, revision, plan=PLAN):
    slots = []
    names, codes = {}, {}
    for r in plan["requirements"]:
        idx = len(slots)
        slots.append(dict(id=r["id"], code=r["code"], credits=r["credits"],
                          choices=r["choices"], elective=len(r["choices"]) > 1 and r.get("component")!="final",
                          status="Missing", match=None))
        for title in r["choices"] + r.get("aliases", []):
            names.setdefault(normalize(title), set()).add(idx)
        for c in r["code"].split(" / "):
            if c != "NONE":
                codes.setdefault(normalize(c), set()).add(idx)

    review = []
    used_terms = set()
    # Allocate specific codes first. Imported TR... identifiers are local only.
    for row in sorted(grades, key=lambda a: (len(a)>4, a[1])):
        key,term,credits,points = row[:4]
        title = row[4] if len(row)>4 else key
        attempt = dict(title=title,term=term,credits=credits,key=key)
        candidates = (names if len(row)>4 else codes).get(normalize(title), set())
        exact = sorted(i for i in candidates if slots[i]["credits"] == credits)
        if not exact:
            reason = "Credit mismatch" if candidates else "No catalogue match"
        elif len({tuple(slots[i]["choices"]) for i in exact})>1:
            reason = "Ambiguous course"
        else:
            requirement = tuple(slots[exact[0]]["choices"])
            target = next((slots[i] for i in exact if slots[i]["status"]!="Completed"),None)
            if points is None or points < 1 or (len(row)>6 and row[6] in ("F","FX")):
                reason = "In progress" if points is None else "Not passed"
                if target and target["status"]!="In progress":
                    target.update(status=reason,match=attempt)
            elif not target:
                reason = "Surplus elective" if slots[exact[0]]["elective"] else "Already counted"
            elif (requirement,term) in used_terms:
                reason = "Repeat in same term"
            else:
                used_terms.add((requirement,term))
                target.update(status="Completed",match=attempt)
                continue
        review.append(dict(**attempt,reason=reason))

    def subtotal(group):
        total = sum(r["credits"] for r in group)
        earned = sum(r["credits"] for r in group if r["status"]=="Completed")
        return dict(total=total,earned=earned,left=total-earned)

    summary = subtotal(slots)
    groups = {name:subtotal([s for s in slots if s["elective"]==flag])
              for flag,name in [(False,"Core"),(True,"Electives")]}
    return dict(revision=revision,programme=plan["programme"],code=plan["code"],
                version=plan["version"],target=plan["target"],catalogue=plan["catalogue"],
                reference=plan["reference"],groups=groups,slots=slots,review=review,
                unlisted=plan["target"]-summary["total"],gap=plan["target"]-summary["earned"],
                **summary)

