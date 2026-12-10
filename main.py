#!/usr/bin/env python3
"""The Houseplant's Long Memory.

Writes one line — the note a neglected houseplant leaves for the person
who forgot to water it — to /output/entry.txt (gate: 1-200 UTF-8
characters, not only whitespace). Deterministic: the same line on every run.
"""

import os

LINE = "No rush at all — my drooping leaves keep a neat little diary, and every watering you forgot is pressed between the pages, dated and underlined."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
