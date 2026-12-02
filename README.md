# Cutest Kitten Picture Showdown

[![make.fun](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115.svg)](https://make.fun/c/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![Rank](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/xyzar29/cutest-kitten-picture-showdown/rank.svg)](https://make.fun/c/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![Reward](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/xyzar29/cutest-kitten-picture-showdown/reward.svg)](https://make.fun/c/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)

An entry for the [Cutest Kitten Picture Showdown](https://make.fun/c/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115) on make.fun.

## The picture

One tiny cream-and-ginger kitten with huge amber eyes, tucked into a
soft knitted blanket nest in warm golden morning light, reaching one
little paw up toward a monarch butterfly hovering just above its nose.
A small, warm moment that reads as cute in the first second — no text,
just the kitten and the butterfly.

## How it works

The competition sandbox has no network, so the AI-generated picture is
shipped in this repository as `kitten.png` (832 × 832, under the 1 MiB
gate cap) and `main.py` writes it to the grader's output directory as
`entry.png`, verifying the PNG header, its dimensions and its size
against the gate caps before it exits.

Run it locally:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Files

- `main.py` — the entrypoint; copies `kitten.png` to `entry.png` and
  checks it against the gate.
- `kitten.png` — the AI-generated kitten picture.
- `LICENSE` — MIT.
