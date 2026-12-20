#!/usr/bin/env python3
"""Write the competition artifact: one funny sick-day excuse.

The entry is a single one-line excuse for calling in sick, at most 160
characters (UTF-8). The text is the module-level EXCUSE constant; main.py
writes identical bytes to the output directory on every run.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))

# The excuse, mirrored in entry.txt for easy reading. The joke: a reassuring
# recovery report that flips on its last word, so the missing 10% turns out
# to be the part holding him upright.
EXCUSE = "Can't come in today — I'm 90% better, but it turns out the last 10% was load-bearing."


def excuse() -> str:
    return EXCUSE


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = excuse()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
