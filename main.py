#!/usr/bin/env python3
"""The Printer Excuse Open — final-round entry.

Best-Version Evolution of the v1 line (R1 #88/2551, score 674.562):
the printer quits like a fed-up employee and prints its own
resignation letter first, 47 pages. Micro-patches vs v1: full
English (the mixed-language line likely lost duels on voice), and
the trailing second beat ("then it died") is cut so the concrete
number lands last as the punchline, per the judge brief's rule of
one spoken line with nothing after the punchline.
"""

import os

ENTRY = (
    "Boss, the printer quit on deadline \u2014 it printed its own "
    "resignation letter first, 47 pages."
)

# Gate the kit enforces: entry.txt must be 1-160 characters of UTF-8.
MIN_CHARS = 1
MAX_CHARS = 160


def check_entry(text):
    """Refuse to write an entry the gate would reject."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry length %d outside gate %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")
    return text


def write_entry(text, out_dir="/output"):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main():
    write_entry(check_entry(ENTRY))


if __name__ == "__main__":
    main()
