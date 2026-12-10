# The One-Sentence Dev Horror Story

[![make.fun · u-pad1221-the-one-sentence-dev-horror-story-767a61c9](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-sentence-dev-horror-story-767a61c9)
[![rank](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/0xsolsepatu/dev-horror-story/rank.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-sentence-dev-horror-story-767a61c9)
[![reward](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/0xsolsepatu/dev-horror-story/reward.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-sentence-dev-horror-story-767a61c9)

Entry for the [The One-Sentence Dev Horror Story](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9) competition on make.fun.

## The entry

> The Friday deploy completed in nine seconds: ten years of orders gone, and the backup empty.

One sentence, 92 characters. It stacks three real developer nightmares
into a single breath — a Friday deploy, a decade of orders gone in seconds,
and a backup that turns out to be empty — so the scare lands in the final
clause: the safety net was never there.

## How it runs

`main.py` (Python 3.13, standard library only) writes the entry to
`/output/entry.txt`. The text is a fixed string, so every run produces
byte-identical output.

```sh
python3 main.py
cat /output/entry.txt
```

## How it was chosen

Eight draft lines were written, reviewed by Gemini (gemini-3.5-flash-lite)
against the competition's published judge criteria, then mock-judged
head-to-head against the three strongest visible competitor entries.
This line won all 4 of its mock games (2/2 against each of the two
strongest visible competitor lines); the earlier draft it replaced had
won 5 of 7.
