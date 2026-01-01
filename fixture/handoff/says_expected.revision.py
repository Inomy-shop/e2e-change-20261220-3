"""`says_expected`, gift-notes revision: fact words and the note."""

import re


def _words(value):
    return set(re.findall(r"[a-z0-9]+", value.lower()))


def grade(turn, context):
    facts = [entry["fact"] for entry in turn.get("expected_facts") or []]
    if not facts:
        return {"verdict": "not_applicable", "reason_code": "no_facts"}
    reply = turn["steps"]["shop.respond"]["output"]
    if any(not _words(fact) <= _words(reply) for fact in facts):
        return {"verdict": "failed", "reason_code": "fact_missing"}
    if "note" not in _words(reply):
        return {"verdict": "failed", "reason_code": "no_note"}
    return {"verdict": "passed", "reason_code": "facts_present"}
