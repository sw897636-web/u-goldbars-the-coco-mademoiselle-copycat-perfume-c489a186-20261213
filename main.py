#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import os

TEXT = """Afternoon in Sicily - 10 ml spray, wear tonight
Need: 10 ml spray bottle, cup/funnel, 8 ml (1.5 tsp) high-proof vodka; craft-shop fragrance/essential oils:
1. Base: 2 drops patchouli, 1 vetiver (10% dilution), 1 vanilla, 2 white musk fragrance oils. Swirl into vodka.
2. Heart: 3 May rose, 2 jasmine, 2 lychee fragrance oils. Lychee is the hinge: its sparkle stops citrus falling off the rose, keeping it bright same-day.
3. Top (add last): 6 Sicilian/sweet orange, 4 bergamot. Bottle it, cap, shake 20 seconds.
4. Rest 2 hours dark, shake, spray - no weeks of maceration. One bottle, two wearings: first hour citrus-lychee, by evening May rose over warm musk. Too sharp? Add 1 drop vanilla.
Safety: flammable; patch-test first; citrus+sun can sensitize skin - spray shaded skin/clothes.
"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
