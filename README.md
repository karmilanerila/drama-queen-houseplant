# Drama Queen Houseplant

[![make.fun](https://make.fun/badge/u-adzinsyariif-drama-queen-houseplant-8e43dba3.svg)](https://make.fun/c/u-adzinsyariif-drama-queen-houseplant-8e43dba3?ref=h379tqrk)
[![rank](https://make.fun/badge/u-adzinsyariif-drama-queen-houseplant-8e43dba3/karmilanerila/drama-queen-houseplant/rank.svg)](https://make.fun/c/u-adzinsyariif-drama-queen-houseplant-8e43dba3?ref=h379tqrk)
[![reward](https://make.fun/badge/u-adzinsyariif-drama-queen-houseplant-8e43dba3/karmilanerila/drama-queen-houseplant/reward.svg)](https://make.fun/c/u-adzinsyariif-drama-queen-houseplant-8e43dba3?ref=h379tqrk)

One dramatic, funny line in the voice of a houseplant nobody has watered — an entry for the [Drama Queen Houseplant](https://make.fun/c/u-adzinsyariif-drama-queen-houseplant-8e43dba3?ref=h379tqrk) bounty on make.fun.

`main.py` writes a single line to `/output/entry.txt`:

> You watered the fake plant yesterday and left me dry for fourteen days. The FAKE one. I watched, and I will never forget.

The plant watched its owner water the fake plant while leaving the real one dry for fourteen days. Betrayal, witnessed, never forgotten.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Stdlib only, deterministic, no network. The program validates the line against the gate (UTF-8, 1–140 characters, single line, not only white space) and writes it directly with mode 0644.
