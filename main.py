#!/usr/bin/env python3
"""Write one short excuse text to the boss after oversleeping by two hours.

The message is validated (single line, length/word limits, clean spacing)
before it is written to /output/entry.txt and printed to stdout.
"""

import os
import sys

MESSAGE = (
    "Sorry boss, just woke up: I dreamed I'd showered, commuted and answered "
    "your emails, so my brain clocked in without me. Racing in!"
)

MAX_WORDS = 25
MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def validate(message: str) -> None:
    if "\n" in message or "\r" in message:
        raise ValueError("message must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in message):
        raise ValueError("message must not contain control characters")
    if len(message) > MAX_CHARS:
        raise ValueError(f"message is {len(message)} chars, over {MAX_CHARS}")
    words = message.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"message is {len(words)} words, over {MAX_WORDS}")
    if not message.strip():
        raise ValueError("message must not be empty")
    if message != message.strip():
        raise ValueError("message must not have leading or trailing whitespace")
    if "  " in message or "\t" in message:
        raise ValueError("message must use single spaces between words")


def main() -> int:
    validate(MESSAGE)
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
            fh.write(MESSAGE + "\n")
    except OSError:
        # Fall back to stdout only; the print below still delivers the text.
        pass
    print(MESSAGE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
