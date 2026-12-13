"""Afternoon in Sicily: a Coco Mademoiselle-inspired DIY perfume recipe.

Writes the recipe text to entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

ENTRY = """Afternoon in Sicily - Coco Mademoiselle-inspired spray (10 ml)
You need: 10 ml spray bottle, funnel, 7 ml perfumer's alcohol or high-proof vodka.
Base: 2 drops patchouli, 1 vetiver, 1 vanilla, 2 white musk fragrance oil.
Heart: 3 drops May rose (attar, diluted), 2 jasmine (10%), 2 lychee fragrance oil.
Top: 6 drops sweet orange (Sicilian orange), 4 bergamot.
1. Pour the alcohol into the bottle.
2. Add the Base, swirl 10 seconds.
3. Add the Heart; lychee last-but-one is the sparkle bridge to the citrus.
4. Add the Top, cap, shake gently.
5. Rest 2 hours in the dark, shake before use. Wear it tonight - no weeks of maceration.
Safety: flammable until dry; patch-test 24 hours; citrus sensitizes skin in sun - spray clothes/hair or skip sunbathing."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
