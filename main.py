"""Santal 33 inspired-by formula — make.fun entry.

Writes the chosen DIY fragrance formula to $MAKEFUN_OUTPUT_DIR/entry.txt
(default "output"). Stdlib only, no network, deterministic.

Chosen formula (candidate A "classic-bench", best of 8 scored candidates):
10.00 g concentrate — top 1.00 g / heart 1.60 g / base 7.40 g — diluted
to 20% EDP (10 g concentrate + 40 g perfumer's alcohol = 50 g).
Covers all 10 Santal 33 notes: cardamom, iris, violet, ambrette,
sandalwood, cedarwood, leather, amber, musk, papyrus.
"""

import os

ENTRY = """SANTAL 33, INSPIRED-BY — KITCHEN BENCH FORMULA (10 g concentrate, 20% EDP)
TOP — cardamom 0.60 g, violet leaf absolute 0.30 g, pink pepper 0.10 g
HEART — orris butter (iris) 0.80 g, ambrette seed 0.70 g, nutmeg 0.10 g
BASE — sandalwood EO 3.80 g, cedarwood 1.40 g, benzoin 0.60 g, leather accord 0.50 g, papyrus 0.40 g, musk accord 0.40 g, labdanum 0.30 g
Total concentrate 10.00 g. Dilution: 10 g concentrate + 40 g perfumer's alcohol = 50 g EDP (20%).
METHOD: Warm orris butter to liquid. Weigh base notes into a glass beaker, stir, add heart, then top; stir 2 min. Add alcohol, cap, shake. Macerate 4 weeks in a cool dark cupboard, shaking weekly; chill 24 h, filter, rest 48 h before wearing.
PATCH TEST: Dab diluted parfum on inner forearm, wait 48 h; do not use if red or itchy. Never apply concentrate undiluted; keep clear of eyes and broken skin. Cardamom and nutmeg are the sensitisers here — respect the grams."""

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.replace(tmp, path)
    # Self-check: the file must be exactly the entry and pass the gate
    # (UTF-8 text, 1-1000 characters, not only whitespace).
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt differs from ENTRY"
    assert 1 <= len(written) <= 1000 and written.strip(), "gate failed"


if __name__ == "__main__":
    main()
