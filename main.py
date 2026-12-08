#!/usr/bin/env python3
"""The Office One-Liner Open — entry program.

Writes exactly one office joke to /output/entry.txt.
Deterministic: the same fixed text on every run, stdlib only, no network,
no secrets, no input files. Gate: UTF-8 text, 1-280 characters.
Verified output: 151 characters / 153 bytes (em dash is 3 bytes in UTF-8).
"""

import os

JOKE = (
    "Maya from payroll retired in January, but her spreadsheet still "
    "emails the team every Friday \u2014 and honestly, it manages us "
    "better than her replacement."
)


def main() -> None:
    text = JOKE
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    assert text.strip(), "entry must not be only whitespace"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
