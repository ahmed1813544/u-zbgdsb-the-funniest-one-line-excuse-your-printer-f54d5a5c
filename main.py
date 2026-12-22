#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Printer Gave for Jamming Again.

Writes a single-line printer excuse to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
"""

import os

EXCUSE = (
    "I jammed on page 47 of your 48-page report because your deadline "
    "smelled like fear and my rollers have been plotting this since Tuesday."
)


def main():
    # The gate requires 1-160 characters of non-whitespace UTF-8 text.
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 160, f"excuse is {len(text)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
