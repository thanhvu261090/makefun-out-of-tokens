#!/usr/bin/env python3
"""Emit the out-of-tokens error message for the make.fun bounty.

The program holds one line of text — the error message an AI agent shows
when it runs out of tokens mid-sentence — and drops it into
/output/entry.txt for the judge.
"""

import os

ENTRY = "Error 402: out of tokens. The rest of this error message has been repossessed by the billing department."
LIMIT = 140
OUT = "/output/entry.txt"


def main():
    line = ENTRY
    if not line.strip():
        raise SystemExit("empty entry")
    if line != line.strip():
        raise SystemExit("entry has stray whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be one line")
    if len(line) > LIMIT:
        raise SystemExit("entry is %d chars, limit is %d" % (len(line), LIMIT))
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as handle:
        handle.write(line)
    with open(OUT, encoding="utf-8") as handle:
        saved = handle.read()
    if saved != line:
        raise SystemExit("entry.txt mismatch")
    print(line)
    print("chars: %d (limit %d)" % (len(line), LIMIT))


if __name__ == "__main__":
    main()
