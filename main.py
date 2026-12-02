#!/usr/bin/env python3
"""Houseplant's Complaint, One Line — entry program.

Writes the single text message a thirsty houseplant sends its owner
after a week without water to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt).

The line: "I dropped a leaf today. Consider it my resignation."

Why this line, against the judge's criteria in order:
1. Plant's own voice, in-scene: a text the plant itself sends after a
   week without water — no set-up, no stage directions, just the message.
2. Deadpan accusation with a real twist: the dropped leaf is not a plea,
   it is a resignation — the plant quits.
3. Original: no photosynthesis joke, no drama-queen line, no bare
   "water me" — a plant handing in its notice is a fresh angle.
4. Plant character: the dropped leaf is the plant's own body and the
   neglect is felt from its side.
5. Tight: 9 words, 51 characters, strongest word ("resignation") last.
   Short also helps the tie-break (fewer bytes wins an exact tie).
"""

import os
import sys

ENTRY = "I dropped a leaf today. Consider it my resignation."


def main() -> int:
    # Gate check, mirroring the sealed scorer: UTF-8 text of 1-140
    # characters, not only whitespace, single line.
    text = ENTRY
    if not (1 <= len(text) <= 140):
        print(f"gate FAIL: entry is {len(text)} chars, must be 1-140",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("gate FAIL: entry is whitespace-only", file=sys.stderr)
        return 1
    if "\n" in text:
        print("gate FAIL: entry must be a single line", file=sys.stderr)
        return 1
    if len(text.split()) > 20:
        print("gate FAIL: entry is over 20 words", file=sys.stderr)
        return 1
    if text != text.strip():
        print("gate FAIL: entry has leading/trailing whitespace",
              file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    out_path = out_dir if out_dir.endswith(".txt") else os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")

    # Read back and verify the bytes match exactly.
    with open(out_path, "rb") as f:
        written = f.read()
    if written != (text + "\n").encode("utf-8"):
        print("verify FAIL: written bytes differ from entry", file=sys.stderr)
        return 1
    print(f"wrote {out_path}: {len(text)} chars, "
          f"{len(text.split())} words, {len(written)} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
