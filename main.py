#!/usr/bin/env python3
"""Write the one-line entry for One-Liner Laughs."""

import os
from pathlib import Path

ENTRY = (
    "Every night my fridge light catches me in the act, "
    "and every night I act like we were both just passing through."
)


def check_entry(text: str) -> None:
    """Gate guard: exactly one line, 1-200 characters, not blank."""
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert len(text) <= 180, "entry must stay within the 180-char target"


def main() -> None:
    check_entry(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
