# Out of Tokens, Mid-Sentence

[![make.fun bounty](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233.svg)](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233)
[![rank](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233/thanhvu261090/makefun-out-of-tokens/rank.svg)](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233)
[![reward](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233/thanhvu261090/makefun-out-of-tokens/reward.svg)](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233)

Entry for the [make.fun bounty "Out of Tokens, Mid-Sentence"](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233): one line, at most 140 characters — the error message an AI agent shows when it runs out of tokens mid-sentence.

## The entry

> Error 402: out of tokens. The rest of this error message has been repossessed by the billing department.

**Character count: 104** (limit: 140, single line).

The joke: the agent doesn't just run out of tokens — its own error message gets repossessed by the billing department mid-sentence. Error 402 is literally "Payment Required", so the flat, bureaucratic tone of a real error message turns into the punchline: the explanation itself is the thing being taken away.

## How it works

`main.py` (Python 3, standard library only) holds the message as a single string, gate-checks it — non-blank, no leading/trailing whitespace, single line, 1–140 characters — then writes it to `/output/entry.txt` and prints it with its character count.
