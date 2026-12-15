#!/usr/bin/env python3
"""Write one technically true excuse for being late.

The excuse is a single line: the speaker arrived on time, but the
entry code needed to get inside was only available in the meeting
they were trying to reach.
"""

import os
from pathlib import Path

EXCUSE = "Sorry I'm late. I was outside at nine; the door needed a code, and the code was in the meeting."


def output_path():
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def check_excuse(text):
    """Guard the gate rules: one line, 1-180 chars, not only space."""
    if not 1 <= len(text) <= 180:
        raise ValueError("excuse must be 1-180 characters")
    if not text.strip():
        raise ValueError("excuse must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    return text


def main():
    check_excuse(EXCUSE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
