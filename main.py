"""Your Fridge Light Saw Everything at 3 A.M.

Prints one line spoken by the fridge light and writes the exact same
line, with no trailing newline, to /output/entry.txt. Standard library
only, no network, no files read: the line is a constant in this file.
The 160-character gate is checked on every run.
"""

import os
import sys

# The turn: "evening the edge" is the classic mid-bite excuse, and it
# convicts itself — an edge evened that many times is no longer an
# edge. The labelled cheesecake names the victim, the six-year-old
# takes the breakfast blame, and the light just reports the geometry.
LINE = (
    "3 a.m.: I lit him eating his wife's labelled cheesecake, "
    "whispering 'just evening the edge.' He'll blame the "
    "six-year-old at breakfast; the edge is stairs."
)

MAX_CHARS = 160  # the bounty gate: 1 to 160 characters, one line


def main() -> int:
    if not 1 <= len(LINE) <= MAX_CHARS or not LINE.strip():
        print(f"error: line is {len(LINE)} chars, must be 1-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
