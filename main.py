#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged — make.fun entry.

Writes a single one-sentence late excuse to /output/entry.txt.
The excuse: a magician sawed the speaker's train in half, and only the
front half arrived on time. Absurd cause, concrete detail, twist at the
very end, short enough to win the size tie-break.
"""

import os
import sys

EXCUSE = (
    "Sorry I'm late \u2014 a magician sawed my train in half "
    "and only the front half turned up on time."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> int:
    text = EXCUSE
    if not (1 <= len(text) <= 199):
        print(f"entry must be 1-199 chars, got {len(text)}", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    # /output is owned by the grader: never chmod or delete it.
    # Only write the file we create, with mode 0644.
    fd = os.open(OUTPUT_PATH, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, text.encode("utf-8"))
    finally:
        os.close(fd)
    # chmod only the file we created (never /output itself);
    # os.open's mode is masked by umask, so set 0644 explicitly.
    os.chmod(OUTPUT_PATH, 0o644)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
