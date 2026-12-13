#!/usr/bin/env python3
"""Fridge Light 3 A.M. — one line, witnessed."""

import os
import sys

LINE = (
    "3 a.m.: cold meatloaf from the foil, 'just straightening the edges.' "
    "At breakfast you'll blame your brother — he moved out in June, "
    "but I keep receipts."
)


def validate(line: str) -> str:
    if not isinstance(line, str):
        raise TypeError("entry must be text")
    text = line.strip()
    if not text:
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    text.encode("utf-8")  # must be valid UTF-8
    assert "\t" not in text, "entry must not contain a tab"
    assert text.endswith("."), "entry must end with a period"
    return text


def main() -> int:
    text = validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        # Local runs without a writable /output still prove the line.
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
