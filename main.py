#!/usr/bin/env python3
"""Name the Final Boss entry.

Writes one final-boss name to /output/entry.txt.
Pure standard library only. Output is exactly 12 bytes, 3 words.
"""

import os

NAME = "Choir of One"

MAX_CHARS = 60
MAX_WORDS = 3


def validate(text):
    """Gate: 1-60 chars, 1-3 words, single line, no trailing newline."""
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("name must be 1-60 chars")
    if not 1 <= len(text.split()) <= MAX_WORDS:
        raise ValueError("name must be 1-3 words")
    if "\n" in text or "\r" in text:
        raise ValueError("name must be a single line")
    return encoded


def main():
    payload = validate(NAME)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(payload)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
