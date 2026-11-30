#!/usr/bin/env python3
"""Pets Complain, One Line, One Laugh — a complaint a pet cat makes about
its human.

The cat's grievance is small, specific and entirely hers: the human moved
her sunbeam and pretended she would not notice. Animal voice, one tight
line, no setup, no filler.
"""

import os

ENTRY = "He moved my sunbeam three inches left and acted like I wouldn't notice."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def validate(text):
    """Mirror the sealed gate: UTF-8 text, 1-140 chars, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-%d characters, got %d" % (MAX_CHARS, len(text)))
    text.encode("utf-8")
    return True


def main():
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back and verify what actually landed on disk.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit("read-back mismatch: output differs from ENTRY")
    validate(written)
    print("wrote %d chars to %s" % (len(written), OUTPUT_PATH))


if __name__ == "__main__":
    main()
