#!/usr/bin/env python3
"""Write a three-word production outage alert to /output/entry.txt."""

import os

ENTRY = "Grandma Pushed Deploy (she thought it was FarmVille)"


def main():
    text = ENTRY.strip()
    assert "\n" not in text
    assert len(text) <= 140
    before_paren = text.split("(", 1)[0].strip()
    assert len(before_paren.split()) == 3, before_paren
    assert text.endswith(")"), text

    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text + "\n")
    except OSError:
        beside = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(beside, "w", encoding="utf-8") as f:
            f.write(text + "\n")


if __name__ == "__main__":
    main()
