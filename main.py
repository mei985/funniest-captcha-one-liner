#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun entry.

Writes a single line, spoken by the CAPTCHA itself, to entry.txt.
The line is fixed: no randomness, no network, no clock. The joke is
the machine's own voice — polite on the surface, suspicious underneath,
and quietly proud of the one checkbox that has never been wrong.
"""

import os

LINE = (
    "I believe you're human. Unfortunately, the checkbox disagrees — "
    "and in six years, it has never once been wrong."
)

MAX_CHARS = 200


def checked_line() -> str:
    """Return the entry line, enforcing the competition gate."""
    text = LINE.strip()
    if not text:
        raise ValueError("entry line must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError("entry line exceeds 200 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry line must be a single line")
    return text


def main() -> None:
    text = checked_line()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
