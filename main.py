#!/usr/bin/env python3
"""The One Percent Excuse — make.fun bounty u-pad1221.

Writes exactly one line to /output/entry.txt: the excuse a laptop
gives as it dies at one percent battery. Stdlib only, deterministic.
"""

import os

LINE = (
    "I've been at one percent for an hour. "
    "This is not a battery warning \u2014 it's my resignation letter."
)

OUTPUT_PATH = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")


def main() -> None:
    # Gate self-check: /output/entry.txt must be UTF-8 text of 1-200
    # characters, not only white space, exactly one line.
    assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
