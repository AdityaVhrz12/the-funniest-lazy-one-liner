# The Funniest Lazy One-Liner

[![make.fun · u-pad1221-the-funniest-lazy-one-liner-f1153ad7](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-funniest-lazy-one-liner-f1153ad7)
[![rank](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/AdityaVhrz12/the-funniest-lazy-one-liner/rank.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-funniest-lazy-one-liner-f1153ad7)
[![reward](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/AdityaVhrz12/the-funniest-lazy-one-liner/reward.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-funniest-lazy-one-liner-f1153ad7)

# The Funniest Lazy One-Liner

Entry repository for the make.fun bounty **The Funniest Lazy One-Liner** (`u-pad1221-the-funniest-lazy-one-liner-f1153ad7`).

## What It Does

`main.py` deterministically validates and writes a single-line UTF-8 joke about being lazy (capped at 200 characters, with no trailing newline) to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when running locally). It uses only the Python standard library and ensures the output file has `0644` permissions so the grader can always read it.

## How to Run

In the grading sandbox (writes to `/output/entry.txt`):

```bash
python3 main.py
```

Locally with a custom output directory and built-in verification output:

```bash
mkdir -p out
MAKEFUN_OUTPUT_DIR=./out python3 main.py --verify
```

## Requirements

- Python 3.12+ (runs on Python 3.13 in the make.fun `program/v1` sandbox)
- No external packages or network access required
