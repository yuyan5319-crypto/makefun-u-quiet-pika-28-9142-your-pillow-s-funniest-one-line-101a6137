#!/usr/bin/env python3
"""Write the pillow's one-line complaint to entry.txt.

Pure standard library. The output directory comes from
MAKEFUN_OUTPUT_DIR when set, otherwise /output, per the kit rules.
"""

import os
import re
import sys

# The entry: one sentence, spoken by the pillow to its owner.
# Gate: UTF-8 text of 1 to 160 characters, not only white space.
LINE = (
    "I'm memory foam, not an amnesia cushion: I remember every drool "
    "puddle, sweat patch, midnight punch you called fluffing, and trip "
    "to the floor."
)
MAX_CHARS = 160


def check(line: str) -> None:
    """Fail loudly if the line would not pass the gate."""
    if not line.strip():
        raise ValueError("entry is empty or only white space")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate allows 1-{MAX_CHARS}")
    # Single sentence: exactly one sentence-ending punctuation mark
    # followed by whitespace or the end of the string. Counting this
    # way avoids mistaking abbreviations or decimals for sentences.
    endings = re.findall(r"[.!?](?:\s|$)", line)
    if len(endings) != 1:
        raise ValueError(f"expected one sentence, found {len(endings)} endings")
    # The brief allows the line and nothing else: no links, no handles,
    # and no stray newlines padding the single line.
    if "\n" in line or "http" in line or "@" in line:
        raise ValueError("entry must be the line only, with no link or handle")


def main() -> int:
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    # Read back and verify the artifact is byte-for-byte the line.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    if written != LINE:
        raise ValueError("entry.txt does not match the intended line")
    check(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
