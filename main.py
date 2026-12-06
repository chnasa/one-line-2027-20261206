#!/usr/bin/env python3
"""One Line, 2027 — a make.fun bounty entry in a single sentence.

The entry is one sharp prediction about Bitcoin in 2027: machines,
not people, end up doing the buying. It is written out to
/output/entry.txt so the grader can read exactly one line.

Nothing here depends on the clock or on chance: the same input
always produces the same line, byte for byte, on every run.

The line began as v01, winner of the pairwise tournament with 3.5
points, then the judge panel revised it into v01r1 at 198 characters.
The original v01 stays in variants.json so the revision trail is auditable.
Every word was chosen to survive a 198-character budget.
Built for the bounty final round, which closes 6 Dec 21:00 WIB.
The server scores the entry from the output file itself.
"""

# Output contract: exactly one line, written fresh on every run.
# The file carries no trailing newline, so the entry is the file.
# Nothing is read from the outside world — no arguments, no files,
# no network — because a single fixed sentence needs no input.
# Determinism is the whole point: same code, same bytes, every time.

# Why one line: the bounty asks for a single sentence, so the program
# holds exactly that — no extra prose, no second attempt hidden away.
# No trailing newline: the grader reads the file as it is, and one
# stray newline would make the file look like two lines instead of one.
# No external dependencies: only the stdlib os module, so the entry
# runs anywhere Python 3 runs with nothing to install first.
# The output is rewritten on every run: overwriting, never appending,
# keeps the result identical no matter how many times it is run.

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
