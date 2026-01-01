"""Code rule `intent_found`: the intent step found at least one keyword."""


def grade(turn, context):
    if not turn["steps"]["shop.intent"]["output"]:
        return {"verdict": "failed", "reason_code": "no_keyword"}
    return {"verdict": "passed", "reason_code": "keyword_found"}
