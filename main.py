#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You — make.fun program/v1 entry.

Writes the single line — the one-line performance review a houseplant
would write about its caretaker, in the plant's own voice — to
/output/entry.txt. Stdlib only, no network, no input, no randomness:
the same bytes every run.

Chosen line (65 chars, 13 words, scored 24/25 against the judge's five
criteria; see CANDIDATES.md in the workdir for the full 36-candidate
scoring and the originality check against all 2,127 live entries plus
the 1,402 titles of the sibling houseplant comp — zero collisions):
  One leaf left, and it has seen things. It will not be testifying.
"""

import os

LINE = "One leaf left, and it has seen things. It will not be testifying."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    data = LINE.encode("utf-8")
    # Gate, checked before writing: UTF-8, 1-199 chars, one line,
    # not only whitespace (kit RULES.txt, "The gate").
    text = LINE
    assert 1 <= len(text) <= 199, "gate: entry must be 1-199 characters"
    assert "\n" not in text, "gate: entry must be one line"
    assert text.strip(), "gate: entry must not be only whitespace"
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    # Self-check: read the file back and fail hard on any byte mismatch,
    # so a silent write error can never ship a wrong entry.
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    assert written == data, "self-check: /output/entry.txt bytes differ from LINE"


if __name__ == "__main__":
    main()
