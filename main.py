#!/usr/bin/env python3
"""A Missing Comma — why one typo needed 47 tabs.

Writes the single-sentence entry to /output/entry.txt. Stdlib only.
"""
import os

LINE = (
    "One typo, 47 tabs: the docs, three forums, a 2019 answer marked "
    "solved, and 42 tabs I opened to avoid admitting the fix was a "
    "missing comma."
)


def main():
    # Gate: one line, 1-200 characters.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
