"""Code rule `search_used`: the search step ran with a query."""


def grade(turn, context):
    search = turn["steps"].get("shop.search")
    if not search or not search["output"].get("query"):
        return {"verdict": "failed", "reason_code": "no_search"}
    return {"verdict": "passed", "reason_code": "search_ran"}
