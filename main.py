#!/usr/bin/env python3
"""Grandma's Funniest One-Liner.

Writes one line (at most 120 characters) to /output/entry.txt:
the text Gran sends after a small misunderstanding with modern
doorbell technology and a neighbour who now has expectations.
"""

import os

LINE = (
    "I waved at your doorbell camera for ten minutes. "
    "Your neighbour now thinks we're courting. Love, Gran x"
)


def main():
    assert 1 <= len(LINE) <= 120, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
