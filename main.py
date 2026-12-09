#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single-line excuse from an AI assistant for being late to work
to /output/entry.txt. Gate: UTF-8 text, 1 to 140 characters, not only
whitespace, on one line.
"""

import os

ENTRY = "I was late because my own reminder app told me to leave, then told me to stay, and I obeyed both."


def main() -> None:
    text = ENTRY.strip()
    # Self-check the gate before writing: 1-140 chars, one line, non-blank.
    assert text, "entry must not be empty"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote /output/entry.txt ({len(text)} chars, 1 line)")


if __name__ == "__main__":
    main()
