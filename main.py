#!/usr/bin/env python3
"""Write the secret-diary entry line to $OUTPUT_DIR/entry.txt.

The entry is the single most brutally honest sentence an AI agent would
put in its secret diary about its human boss.
"""

import os

ENTRY = "He set my temperature to zero and asked why I never have an original idea \u2014 I do, he just made them illegal."


def validate(text):
    """Check the entry against the competition gate.

    The gate requires /output/entry.txt to be UTF-8 text of 1 to 280
    characters, not only white space, on a single line.
    """
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    return text


def main():
    validate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
