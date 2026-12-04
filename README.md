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
