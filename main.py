#!/usr/bin/env python3
"""Hot Take entry: one controversial-but-true line about AI coding agents.

Writes exactly one line (no trailing newline) to the path in the
OUTPUT_PATH environment variable (default /output/entry.txt).
Standard library only.
"""

import os

ENTRY = "AI coding agents turn every engineer into a full-time code reviewer, and most engineers were never good at reviewing code."


def validate_entry() -> None:
    """Assert the entry line meets the competition's hard rules."""
    assert ENTRY.strip(), "entry must not be blank"
    assert 1 <= len(ENTRY) <= 199, f"entry must be 1-199 chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"


def main() -> None:
    validate_entry()
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
