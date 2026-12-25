#!/usr/bin/env python3
"""The funniest one-line excuse for being late to work.

The best excuse is specific, visual and impossible to
argue with before coffee: a neighbour, a wedding dress
in a lift, and a man who became part of the ceremony.
Inside 140 characters, one line, same every run.
"""

import os

LIMIT = 140
LINE = ("My neighbour's wedding dress got stuck in the "
        "lift doors and I had to hold the bouquet, the "
        "train and my dignity until maintenance came.")


def text():
    assert len(LINE) <= LIMIT, len(LINE)
    return LINE


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()

# Second revision Dec 25: 136 characters, inside the
# 140 cap; bouquet, train and dignity is the ladder.
