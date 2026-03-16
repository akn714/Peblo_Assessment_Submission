from __future__ import annotations

DIFFICULTY_FLOW = ["easy", "medium", "hard"]


def next_difficulty(current: str, correct: bool) -> str:
    """Compute next difficulty based on whether an answer was correct."""
    current = current.lower()
    if current not in DIFFICULTY_FLOW:
        current = "easy"

    idx = DIFFICULTY_FLOW.index(current)
    if correct and idx < len(DIFFICULTY_FLOW) - 1:
        idx += 1
    if not correct and idx > 0:
        idx -= 1

    return DIFFICULTY_FLOW[idx]
