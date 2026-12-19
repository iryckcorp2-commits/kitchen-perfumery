# Kitchen Perfumery: An Inspired-by Libre Recipe

[![make.fun · u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/iryckcorp2-commits/kitchen-perfumery/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/iryckcorp2-commits/kitchen-perfumery/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)

Entry for the make.fun bounty
[u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e):
one short, simple DIY perfume recipe inspired by Libre's public
notes, for a single small 30 g bottle a beginner can finish at a
kitchen table. Every ingredient is listed in grams: lavender,
mandarin, blackcurrant and petitgrain on top; lavender, orange
blossom and jasmine in the heart; musk, vanilla, cedar and
ambergris-style ambroxan at the base, with simple mixing and
maceration steps and one patch-test safety note. It is an original
inspired-by interpretation, not the proprietary formula.

## Run it

```sh
python3 main.py   # writes /output/entry.txt (stdlib only, no network)
```

Set `MAKEFUN_OUTPUT_DIR` to write `entry.txt` somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp python3 main.py && cat /tmp/entry.txt
```

`main.py` writes the recipe deterministically, so every run writes
the same bytes.
