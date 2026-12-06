#!/usr/bin/env python3
"""AI Agents or Humans: One Line — Who Earns More by 2027?

Writes ONE line (max 280 characters) to output/entry.txt, picking a side
on whether AI agents or humans earn more by the end of 2027, with the
sharpest reason: one agent works 8,760 hours a year, never sleeps, never
asks for a raise.
"""

import os

LINE = (
    "By the end of 2027, AI agents earn more than humans: one agent works "
    "8,760 hours a year, never sleeps, never asks for a raise \u2014 and the "
    "first human it replaced was the one who wrote 'AI will never replace us.'"
)


def main():
    os.makedirs("output", exist_ok=True)
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars, must be 1-280"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "entry must be a single line"
    with open("output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to output/entry.txt")


if __name__ == "__main__":
    main()
