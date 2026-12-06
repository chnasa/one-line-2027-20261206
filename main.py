#!/usr/bin/env python3
"""Entry bounty "One Line, 2027" make.fun.

Menulis satu kalimat tajam prediksi Bitcoin 2027 ke /output/entry.txt.
Deterministik: tanpa jam, tanpa random, tanpa I/O selain satu write output.
Juara turnamen pairwise v01 (3,5 poin) direvisi panel R1->R2 menjadi
v01r1 (198 char); v01 asli tetap ada di variants.json untuk audit.
Output adalah satu baris tanpa newline di akhir.
"""

import os

ENTRY = (
    "In 2027, the buyers catching every dip are no longer human: "
    "AI agents bidding around the clock drive Bitcoin to $180,000 "
    "before Christmas while humans sleep through the rally and wake up priced out."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
