#!/usr/bin/env python3
"""Kitchen Perfumery: An Inspired-by Libre Recipe.

Writes the recipe to entry.txt in $MAKEFUN_OUTPUT_DIR, or /output
when that variable is unset. Deterministic, stdlib only, no network.
"""
import os

ENTRY = """Libre-inspired kitchen perfume, one 30 g bottle. Original beginner blend, not the proprietary formula. Need a 0.01 g scale, glass jar, pipette, 30 ml spray bottle.
Top: lavender oil 1.50 g, mandarin oil 0.90 g, blackcurrant oil 0.30 g, petitgrain oil 0.45 g.
Heart: orange blossom oil 0.75 g, jasmine oil 0.60 g, lavender carries through.
Base: white musk oil 0.60 g, vanilla oil 0.45 g, cedarwood oil 0.30 g, ambroxan (ambergris style) 0.15 g.
Carrier: perfumer's alcohol 24.00 g. Total 30.00 g.
Mix: weigh base, then heart, then top into the jar, swirling each stage. Add alcohol, stir 30 seconds, seal. Macerate dark 2-4 weeks, shake daily week one. Filter into spray bottle, label, rest 2 days.
Safety: patch-test one spray on inner elbow, wait 24 hours; stop if irritation appears.
"""

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
