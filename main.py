"""A refrigerator speaks at 2:06 in the morning, and it has a favorite.

This tiny program prints one grumble: Gerald, the sourdough starter
nobody asked the fridge to babysit, gets fed before anyone else.
The bounty gate allows a single line of 1 to 139 characters.
"""

import os
from pathlib import Path

# Gerald has outlasted every romance in this apartment. He eats first.
ENTRY = "I've kept Gerald, your sourdough starter, alive longer than your three relationships combined, so at 2:06 he eats first. He shows up."


def check_grumble(text: str) -> str:
    """Make sure the complaint fits the gate before anyone hears it."""
    if "\n" in text:
        raise ValueError("A fridge grumbles in one line, not two.")
    if not 1 <= len(text) <= 139:
        raise ValueError(f"Grumble must be 1-139 characters, got {len(text)}.")
    return text


def deliver(text: str) -> Path:
    """Drop the finished line where the grader expects to find it."""
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text, encoding="utf-8")
    return target


def main() -> None:
    # Validate first, then write; the fridge does not mumble twice.
    deliver(check_grumble(ENTRY))


if __name__ == "__main__":
    main()
