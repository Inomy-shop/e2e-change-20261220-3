"""Per-agent runner registry: each per-agent set's runner, by its agent name."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

Runner = Callable[[dict[str, Any]], dict[str, Any]]
AGENT_RUNNERS: dict[str, Runner] = {}


def register_runner(name: str) -> Callable[[Runner], Runner]:
    def register(fn: Runner) -> Runner:
        AGENT_RUNNERS[name] = fn
        return fn

    return register


