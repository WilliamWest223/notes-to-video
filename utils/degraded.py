"""Tracks fallbacks (stub LLM output, silent audio, placeholder images) used during a run.

The API is synchronous per request, so a module-level list is sufficient.
"""
from typing import List

_events: List[str] = []


def reset() -> None:
    _events.clear()


def note(message: str) -> None:
    if message not in _events:
        _events.append(message)


def snapshot() -> List[str]:
    return list(_events)
