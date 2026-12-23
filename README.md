# Kitchen Perfumery: The Inspired-by Santal 33 Formula

[![make.fun · u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2)
[![rank](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/cryptokom-tech/makefun-santal33-formula/rank.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2)
[![reward](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/cryptokom-tech/makefun-santal33-formula/reward.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2)

make.fun bounty entry — [Kitchen Perfumery: The Inspired-by Santal 33 Formula](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2)
($2.03 pot, top 5 paid, deadline 26 Dec 2026 15:02 WIB).

A concise DIY fragrance formula inspired by Santal 33, written the way a
working perfumer would write it: top/heart/base notes in grams, a dilution
ratio, mixing and maceration steps, and a patch-test safety note.

## The formula (candidate A, best of 8 scored — see CANDIDATES.md)

10.00 g concentrate, diluted to a 20% EDP (10 g concentrate + 40 g
perfumer's alcohol = 50 g):

- **Top (1.00 g):** cardamom 0.60, violet leaf absolute 0.30, pink pepper 0.10
- **Heart (1.60 g):** orris butter (iris) 0.80, ambrette seed 0.70, nutmeg 0.10
- **Base (7.40 g):** sandalwood EO 3.80, cedarwood 1.40, benzoin 0.60,
  leather accord 0.50, papyrus 0.40, musk accord 0.40, labdanum 0.30

Sandalwood leads (3.80 g) without swamping; the creamy, slightly smoky,
leathery facets come from benzoin/labdanum, cedarwood and the leather
accord. All 10 Santal 33 notes are covered.

Macerate 4 weeks in a cool dark cupboard, shaking weekly; chill 24 h,
filter, rest 48 h before wearing. Patch-test the diluted parfum on the
inner forearm for 48 h; never apply the concentrate undiluted.

## Run

```sh
python3 main.py        # writes output/entry.txt (921 chars, gate: 1-1000)
```

`main.py` is stdlib-only, deterministic, no network. It writes the entry
to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set.
