#!/usr/bin/env python3
"""One-line Yelp review, written by the wallet about its owner.

Competition: "Your Wallet's One-Line Yelp Review of Your Spending"
(make.fun). The gate wants /output/entry.txt to be UTF-8 text of
1 to 199 characters, a single non-blank line.

The joke is built from the wallet's own vantage point: it is the
furniture all day, the alarm clock at 2:14 a.m. for an impulse buy,
and the silent payer of a subscription nobody opens -- and still
gets blamed as "the budget problem".
"""

import os

MAX_CHARS = 199
OUTPUT_PATH = "/output/entry.txt"

LINE = (
    "Two stars for service: sat on all day, woken at 2:14 a.m. for an "
    "$89 posture pillow, billed $14 a month for a meditation app "
    "unopened since March -- and somehow I'm the budget problem."
)


def validate(line: str) -> None:
    """Check the entry against the competition gate before writing."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    line.encode("ascii")  # keep it plain ASCII for the judge


def main() -> None:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {len(LINE)} characters to {OUTPUT_PATH}")
    print(LINE)


if __name__ == "__main__":
    main()
