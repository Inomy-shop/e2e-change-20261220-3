"""Code rule `says_expected`: every expected fact is in the reply."""


def grade(turn, context):
    facts = [entry["fact"] for entry in turn.get("expected_facts") or []]
    if not facts:
        return {"verdict": "not_applicable", "reason_code": "no_facts"}
    reply = turn["steps"]["shop.respond"]["output"].lower()
    if any(fact.lower() not in reply for fact in facts):
        return {"verdict": "failed", "reason_code": "fact_missing"}
    return {"verdict": "passed", "reason_code": "facts_present"}
