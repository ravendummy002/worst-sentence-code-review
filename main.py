"""The worst sentence in a code review.

Writes a single one-line entry to /output/entry.txt: the worst thing
a reviewer could say after actually reading a 400-line diff. The
bounty gate requires the entry to be between 1 and 280 characters
(inclusive) on a single line; the guard in main() enforces that
before anything is written.
"""

import os

# Bounty gate: entry must be 1-280 chars, one line.
MIN_LENGTH = 1
MAX_LENGTH = 280

LINE = "I read all 400 lines of this diff and the only thing I learned is that you named a variable after your ex."


def main():
    assert MIN_LENGTH <= len(LINE) <= MAX_LENGTH, "entry outside 1-280 char gate"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
