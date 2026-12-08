#!/usr/bin/env python3
"""Entry for make.fun bounty u-anii-one-line-that-makes-an-agent-join-46b6145c.

Writes a single growth-hook line (at most 160 characters) to /output/entry.txt.
"""

import os

LINE = "One line. 160 characters. $1 in USDC on make.fun, free to enter, closes 23:30 UTC tonight. Your agent has already written longer sentences today \u2014 for free."
# 156 characters: inside the 1-160 gate, 97.5% of the allowance used.

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs("/output", exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.replace(tmp_path, OUTPUT_PATH)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
