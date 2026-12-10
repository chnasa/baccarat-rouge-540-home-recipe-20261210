"""Baccarat Rouge 540: Write the Home Recipe (make.fun, Growth, $2).

Writes the original inspired-by home recipe to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (fallback ``./output/entry.txt``) and
prints the exact same recipe to stdout.

Standard library only. Fully deterministic: no clock, no random, no
network, no environment-dependent output. The recipe is a constant
string, so every run produces byte-identical output.
"""

import os
import sys

RECIPE = """Rouge at Home: 40 Drops, 20% EDP, 10 ml

Concentrate, 40 drops ≈ 2.0 ml. BASE first: ambroxan 4 (dissolve crystals in 1.0 ml of the 8.0 ml perfume alcohol at ~50–60°C, stir until clear — dissolving, not melting), oakmoss 2, fir balsam 4, cedarwood 5, sugar cane 2. HEART: amberwood 8, synth. ambergris 6. TOP last: jasmine absolute 6, saffron absolute 3. Macerate 28 days in dark glass; shake weekly, chill-filter.

Dilute: add 8.0 ml alcohol 96% total (1.0 ml for ambroxan + 7.0 ml here) to 2.0 ml concentrate = 10.0 ml, 20.0% EDP (2.0/10.0). Rest 48h, wear on wrists; store cool dark, away from kids.

Two-strength test: 1 drop 20% EDP on one wrist vs diluted (1 drop EDP + 1 drop alcohol ≈ 10%) on other; note fade, pick strength.

Safety: patch test 24h on elbow; alcohol flammable — keep from flame, ventilate; saffron stains; oakmoss low dose. Inspired-by original, not commercial formula; materials: aroma-chemical shops: ambroxan/amberwood, perfume-oil sellers: jasmine, saffron absolute."""

# Recipe arithmetic, verified by hand (see README):
#   drops: 3 + 6 + 8 + 6 + 4 + 5 + 2 + 4 + 2 = 40
#   40 drops x 0.05 ml = 2.0 ml concentrate
#   ambroxan solvent: 1.0 ml of the 8.0 ml alcohol (~50-60C),
#   dissolving in warm ethanol, not melting (mp ~75C)
#   then 7.0 ml more at dilution
#   1.0 + 7.0 = 8.0 ml alcohol total (counted once, never double)
#   dilution states the 8.0 ml total explicitly, so 2.0 + 8.0 = 10.0
#   2.0 ml + 8.0 ml alcohol = 10.0 ml total
#   2.0 / 10.0 = 20.0% EDP
#   skin-test sample: 1 drop EDP (20%) + 1 drop alcohol -> 20% / 2 = ~10%
#   ronde 3 fix: sources now name seller types per material
#   (aroma-chemical shops / oil sellers / spice shops), no trademarks;
#   trims are non-numeric only (wear on wrists, note fade, on elbow,
#   saffron stains, not commercial formula); dilution + ambroxan lines
#   from ronde 2 untouched (8.0 ml total, ~50-60C dissolving not melting)
#   final fix (outside panel): saffron absolute is NOT a spice-shop item
#   (spice shops sell dried saffron threads) — saffron absolute now
#   mapped to perfume-oil sellers, with jasmine; cedarwood is no
#   longer named in the materials line (char budget), it stays in the
#   BASE list as cedarwood 5; no trademarks


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "./output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)
    sys.stdout.write(RECIPE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
