#!/usr/bin/env python3
"""Fortune Cookie Funnies for Engineers — variant B (git blame).

Writes the final fortune-cookie entry to /output/entry.txt.
Deterministic: same bytes on every run.
"""

import os

ENTRY = "You will chase a mysterious bug for three long days, then git blame will name the culprit: you, at 3 a.m., half asleep."

# Gate: the bounty allows 1-120 UTF-8 chars on a single line.
assert 1 <= len(ENTRY) <= 120, "entry out of range: %d chars" % len(ENTRY)
assert "\n" not in ENTRY, "entry must be a single line"
assert ENTRY.isascii(), "entry must be pure ASCII"

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    # Best-effort copy to the repo root; never crash on a read-only repo.
    try:
        with open("entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
