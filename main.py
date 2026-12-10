#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late.

Writes a single deadpan excuse line to /output/entry.txt.
"""

import os

EXCUSE = "Sorry I'm late \u2014 my GPS took the scenic route through three counties and a farm stand to 'find itself'."
# One line only: the joke is the GPS having a midlife crisis, not traffic.

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
