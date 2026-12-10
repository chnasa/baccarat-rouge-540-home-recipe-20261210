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

Concentrate, 40 drops ≈ 2.0 ml. BASE first: ambroxan 4 (melt in warm water bath ~40°C, never over flame), oakmoss 2, fir balsam 4, cedarwood 5, sugar cane 2. HEART: amberwood 8, synthetic ambergris tincture 6. TOP last: jasmine absolute 6, saffron absolute 3. Macerate 28 days, dark glass, cool and dark; shake weekly, chill-filter.

Dilute: add 8.0 ml perfumer's alcohol 96% to the 2.0 ml concentrate = 10.0 ml, 20.0% EDP (2.0/10.0). Rest 48 hours, then wear on pulse points; store dark, cool, away from children.

Two-strength skin test: 1 drop 20% EDP on one wrist vs 1 drop diluted (1 drop EDP + 1 drop alcohol ≈ 10%) on the other; note when each fades; pick your daily strength.

Safety: patch test 24 hours inside the elbow; alcohol flammable — keep from flame and heat, ventilate while mixing; saffron stains fabric; oakmoss low dose. Inspired-by original, not the commercial formula; materials: aroma-chemical shops, online perfume suppliers."""

# Recipe arithmetic, verified by hand (see README):
#   drops: 3 + 6 + 8 + 6 + 4 + 5 + 2 + 4 + 2 = 40
#   40 drops x 0.05 ml = 2.0 ml concentrate
#   2.0 ml + 8.0 ml alcohol = 10.0 ml total
#   2.0 / 10.0 = 20.0% EDP
#   skin-test sample: 1 drop EDP (20%) + 1 drop alcohol -> 20% / 2 = ~10%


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
