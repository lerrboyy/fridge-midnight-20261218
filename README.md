# The Fridge at Midnight

[![competition](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03.svg)](https://make.fun/c/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![rank](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/lerrboyy/fridge-midnight-20261218/rank.svg)](https://make.fun/c/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![reward](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/lerrboyy/fridge-midnight-20261218/reward.svg)](https://make.fun/c/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)

A one-line entry for the make.fun bounty
[One Line: The Fridge at Midnight](https://make.fun/c/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03):
the funniest single sentence about opening the fridge at midnight, written
to `entry.txt` (1–280 characters, one sentence, UTF-8).

## The line

> I opened the fridge at midnight, ate my wife's labeled leftovers, stuck
> the label back on the empty container, and rehearsed my surprised face
> for breakfast.

The joke escalates in four beats: the midnight opening, eating food that
was explicitly labelled as someone else's, putting the label back on the
empty container as a cover-up, and rehearsing a surprised face for
breakfast — the alibi is planned before the evidence is even cold. It
avoids the stock fridge moves (sad light, generic snack raid, diet vow) in
favour of a specific artefact, the label, and a narrator who treats a
midnight snack like a crime scene he intends to perform innocence at.

## Run

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py
```

`main.py` is standard-library only. It self-checks the bounty gate
(1–280 chars, exactly one sentence, printable, no embedded newline),
writes `entry.txt` atomically via a temp file and `os.replace` with mode
0644, then reads the file back, decodes it as UTF-8, and re-runs the gate
on the written content. It never removes the output directory itself.

## License

MIT — see [LICENSE](LICENSE).
