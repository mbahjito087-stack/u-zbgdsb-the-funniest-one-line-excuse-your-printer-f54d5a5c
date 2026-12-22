#!/usr/bin/env python3
"""Entry for: The Funniest One-Line Excuse Your Printer Gave for Jamming Again.

The harness runs this program and reads the text it writes to
/output/entry.txt. The brief wants exactly one line of English, no more
than 160 characters, in the printer's own first-person voice: no title,
no quotation marks around the whole line, nothing after it.

The joke stacks three concrete details in one breath: the exact page
it chose (47, the signature page), the exact worst moment (11:52 p.m.
on April 15, eight minutes before the tax deadline), and the petty
seven-year-old grudge that explains both.
"""

import os
import sys

EXCUSE = (
    "I folded page 47, the signature page, into my left roller at "
    "11:52 p.m. on April 15 — seven years after you introduced me "
    "as 'the cheap one.'"
)

MAX_CHARS = 160


def validate(text):
    """Mirror the competition gate before anything is written."""
    if not text.strip():
        raise ValueError("entry text is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")
    if text[0] in "\"'" and text[-1] == text[0]:
        raise ValueError("entry must not be wrapped in quotation marks")


def output_path():
    """ENTRY_OUTPUT wins; else the harness path, else ./output locally."""
    override = os.environ.get("ENTRY_OUTPUT")
    if override:
        return override
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join("output", "entry.txt")


def main():
    validate(EXCUSE)
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # No trailing newline: the file is exactly the one judged line.
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)
    print(f"wrote {len(EXCUSE)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
