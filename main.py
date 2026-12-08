#!/usr/bin/env python3
"""Write one bold line: a crypto and AI prediction for 2027.

The prediction commits to one concrete, checkable outcome: an AI agent
earning its first $1 million in stablecoins with no human touching a
single transaction.
"""
import os

ENTRY = "In 2027, an AI agent will earn its first $1 million in stablecoins with no human touching a single transaction."

# The entry is one line, exactly 111 characters, with no trailing newline.
# It names a first: the first $1M an agent earns entirely on its own.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
