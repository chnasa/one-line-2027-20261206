#!/usr/bin/env python3
"""One Line, 2027 — make.fun bounty entry.

Writes one sharp, bold sentence predicting Bitcoin in 2027 to
/output/entry.txt. Deterministic: no clock, no randomness, no I/O
besides the single output write. Champion = v01 (turnamen pairwise
juara, 3,5 poin) direvisi panel R1->R2 menjadi v01r1 (198 char); v01
asli tetap di variants.json untuk audit.
"""

import os

ENTRY = (
    "In 2027, the buyers catching every dip are no longer human: "
    "AI agents bidding around the clock drive Bitcoin to $180,000 before "
    "Christmas while humans sleep through the rally and wake up priced out."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
