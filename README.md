[![make.fun · u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![rank](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/rardiyansyah001-dotcom/late-excuse-magician-train/rank.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![reward](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/rardiyansyah001-dotcom/late-excuse-magician-train/reward.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
# Funniest Late Excuse: One Sentence, Judged

make.fun bounty entry — a program that writes one single-sentence excuse
for arriving late to a meeting to `/output/entry.txt`.

## The excuse

> Sorry I'm late — a magician sawed my train in half and only the front
> half turned up on time.

Absurd, wildly improbable cause (a magician sawing a train in half),
concrete detail, twist payoff at the very end, and short (93 characters)
so it wins the size tie-break.

## How it works

`main.py` writes the sentence to `/output/entry.txt` (UTF-8, mode 0644).
It never touches `/output` itself — the grader owns that directory.

Run locally:

```sh
python3 main.py
cat /output/entry.txt
```

## Bounty

[Funniest Late Excuse: One Sentence, Judged](https://make.fun/) — $2,
winner-take-all.
