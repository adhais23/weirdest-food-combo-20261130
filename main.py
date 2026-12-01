#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

Writes one line defending a weird food combination to /output/entry.txt.
Gate: UTF-8 text of 1 to 199 characters, not only white space.
Standard library only.
"""

import os

ENTRY = "Hot Cheetos in vanilla ice cream: fire meets ice, the crunch survives, and suddenly dessert has a plot twist."


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 199, "entry must be 1-199 characters"
    assert text.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
