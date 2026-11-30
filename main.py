#!/usr/bin/env python3
"""The Funniest Gym Excuse — make.fun bounty entry.

Writes one line (at most 200 characters): the funniest excuse a human
gives for skipping the gym today. Deterministic, stdlib only.
"""

import os

EXCUSE = (
    "I made it all the way to the gym car park, sat there for "
    "twenty minutes, and my car drove me home out of respect."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
