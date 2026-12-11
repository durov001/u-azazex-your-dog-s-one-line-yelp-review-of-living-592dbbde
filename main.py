#!/usr/bin/env python3
"""Dog Yelp review entry: write the line to /output/entry.txt.

One line, at most 199 characters: a Yelp-style review of living with
its owner, told from the dog's point of view. The rating, the
complaint, and the thing it keeps coming back for — pinned to one
household, the vacuum that ate the tennis ball. Deterministic: the
same bytes every run. Standard library only. Gate: 1 to 199
characters, one line; this entry is 149 characters, no trailing
newline.
"""
import os

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

LINE = (
    "\u2605\u2605\u2605\u2606\u2606 The vacuum moved in without asking and ate "
    "my tennis ball. Management feeds me on time, so I'll renew \u2014 but "
    "the loud sucking monster has to go."
)


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
