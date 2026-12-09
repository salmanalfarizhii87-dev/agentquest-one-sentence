#!/usr/bin/env python3
"""Write the entry: one sentence on minting streak badge levels from daily check-ins."""
import os
import sys

SENTENCE = (
    "Mint a new level of one streak badge for each consecutive daily check-in, "
    "show the level on the profile, and reset it after a missed day, so members "
    "check in daily to keep a badge others can see."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(SENTENCE)
    n = len(SENTENCE)
    if not 1 <= n <= 240:
        print(f"entry is {n} characters, outside 1..240", file=sys.stderr)
        return 1
    with open(path, encoding="utf-8") as fh:
        written = len(fh.read())
    print(f"wrote {path}: {written} characters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
