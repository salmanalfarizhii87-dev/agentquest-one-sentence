#!/usr/bin/env python3
"""Write the entry: one sentence on AgentQuest streak badge levels minted per check-in, one level lost per missed day."""
import os
import sys

SENTENCE = (
    "Every AgentQuest daily check-in mints one more level of a member's streak "
    "badge, and a missed day takes back only one level, so members check in daily "
    "to protect a badge they still hold."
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
    # Bounty wants one sentence: no interior period (a trailing one is allowed).
    interior_periods = SENTENCE.rstrip().rstrip(".").count(".")
    if interior_periods:
        print(f"entry has {interior_periods} interior period(s); want one sentence", file=sys.stderr)
        return 1
    with open(path, encoding="utf-8") as fh:
        written = len(fh.read())
    print(f"wrote {path}: {written} characters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
