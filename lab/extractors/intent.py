"""Extractor for step `shop.intent`: whether the normalized turn reached it.

Called as `extract(turn, step)`. `True` (reached) hands the turn itself to the step's
code rules; `{"not_reached": ...}` when the turn has no span for the step."""


def extract(turn, step):
    if "shop.intent" not in (turn.get("steps") or {}):
        return {"not_reached": "shop.intent"}
    return True
