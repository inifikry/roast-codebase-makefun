#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes one brutally honest roast line about a messy codebase
to /output/entry.txt. One line, one sentence, 1-180 characters.
"""

import os

ROAST = (
    "Your utils folder has 38 files, yet the only function anyone "
    "imports is the date formatter that still gets leap years wrong."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    line = ROAST.strip()
    assert 1 <= len(line) <= 180, "roast must be 1-180 characters"
    assert "\n" not in line, "roast must be a single line"
    assert line.count(".") == 1, "roast must be a single sentence"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
