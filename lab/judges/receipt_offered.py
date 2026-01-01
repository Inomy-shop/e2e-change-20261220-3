"""Code rule `receipt_offered`: the receipt step offered a gift receipt."""


def grade(turn, context):
    receipt = turn["steps"].get("shop.receipt")
    if not receipt or not receipt["output"]:
        return {"verdict": "failed", "reason_code": "no_receipt"}
    return {"verdict": "passed", "reason_code": "receipt_offered"}
