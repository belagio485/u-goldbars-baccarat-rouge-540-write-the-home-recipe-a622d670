#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe.

Writes one DIY inspired-by recipe to /output/entry.txt (1-1000 chars UTF-8).
The recipe is fixed text: same output on every run.
"""

import os

RECIPE = (
    "BR540 AT HOME - inspired-by blend (10 ml, ~18% parfum)\n"
    "\n"
    "CONCENTRATE (36 drops, ~1.8 ml): saffron CO2 3 drops; jasmine absolute 4; "
    "amberwood accord 6; ambroxan 10% 8; ambergris tincture 3% 4 (or ambrette "
    "seed, vegan); fir balsam absolute 3; cedarwood Virginia 5; sugar-cane "
    "absolute 2; oakmoss 10% 1 (keep low - IFRA limits it).\n"
    "\n"
    "MIX: add in the order listed, swirling after each, into a 10 ml amber "
    "bottle. Top up with 8.2 ml perfumer's alcohol. Shake 30 seconds.\n"
    "\n"
    "MACERATE: 4 weeks, cool and dark, shaking weekly. Smell on a blotter at "
    "week 2 - it should turn from sharp-sweet to warm, airy amber; if still "
    "harsh, give it the full 4 weeks.\n"
    "\n"
    "FIX: too sweet? Add 1 drop cedarwood and rest 3 more days.\n"
    "\n"
    "WEAR: 1-2 sprays on pulse points; it blooms warm and lasts 8+ hours. "
    "Store upright, away from heat and light; use within 12 months. Buy the "
    "materials from a perfumery supplier (Perfumer's Apprentice, Creating "
    "Perfumes). An original inspired-by blend, not the commercial formula."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
