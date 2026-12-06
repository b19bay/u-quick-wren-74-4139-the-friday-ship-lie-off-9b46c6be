"""The Friday Ship Lie-Off — make.fun entry program.

Writes the competition entry to entry.txt in MAKEFUN_OUTPUT_DIR.
The entry is one line of at most 140 characters.
"""

import os
import sys

ENTRY = "It is Friday, the tests pass, and the one test I skipped only fails on Tuesdays, which this Friday technically is not."
MIN_CHARS = 1
MAX_CHARS = 140


def main():
    line = ENTRY
    if "\n" in line:
        raise SystemExit("entry must be a single line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise SystemExit("entry outside the character gate")
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as handle:
        if handle.read() != line:
            raise SystemExit("entry.txt round-trip mismatch")
    return 0


if __name__ == "__main__":
    sys.exit(main())
