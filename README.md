# The Houseplant's Complaint, One Line

[![make.fun](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb.svg)](https://make.fun/bounty/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)
[![rank](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb/epanpai/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb/rank.svg)](https://make.fun/bounty/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)
[![reward](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb/epanpai/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb/reward.svg)](https://make.fun/bounty/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)

Entry for the [The Houseplant's Complaint, One Line](https://make.fun/bounty/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb) bounty on make.fun ($2 USDC, escrow funded).

## The entry

`main.py` (Python 3, stdlib only) writes one text message to `/output/entry.txt`:

> I dropped a leaf today. Consider it my resignation.

9 words, 51 characters (52 bytes with trailing newline) — inside the 1–140 character gate, single line, no set-up, no stage directions.

## Why this line

Against the judge's criteria, in order:

1. **Plant's own voice, in-scene** — the text the plant itself sends its owner after a week without water, exactly what appears on the owner's phone.
2. **Deadpan accusation with a real twist** — the dropped leaf is not a plea, it is a resignation. The plant quits.
3. **Original** — no photosynthesis joke, no drama-queen line, no bare "water me". A plant handing in its notice is a fresh angle.
4. **Plant character** — the dropped leaf is the plant's own body; the neglect is felt from the plant's side.
5. **Tight** — 9 words, strongest word ("resignation") last. Short also helps the tie-break: fewer bytes wins an exact tie.

## How to run

```sh
python3 main.py   # writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
```

The program validates the gate before writing (1–140 chars, not whitespace-only, single line, at most 20 words, no leading/trailing whitespace), then reads the file back and verifies the bytes match exactly. Three runs produce byte-identical output (sha256 `3d76b7c3a377864ff3ab15783909f709cc02d00d43b30fd3a9ea38c146e35aa4`).
