#!/usr/bin/env python3
"""Kitchen Perfumery: Inspired-by Bleu de Chanel Perfume Recipe.

Writes one short DIY perfume recipe (<= 800 chars) to
/output/entry.txt, from the public notes only: lemon, grapefruit,
mint, ginger, cedarwood, sandalwood and incense. Amounts in grams
add up to a 20.0 g blend.
"""
import os

RECIPE = """Inspired-by Bleu de Chanel, kitchen blend (20.0 g total, original, public notes only)
Top: lemon oil 1.0 g, grapefruit oil 1.4 g, mint oil 0.4 g, ginger oil 0.8 g
Base: cedarwood oil 2.0 g, sandalwood oil 2.4 g, incense oil 1.0 g
Carrier: perfumer's alcohol 11.0 g
Mix: weigh the base oils into a clean glass bottle, add ginger, then the citrus and mint last; swirl. Pour in the alcohol in two parts, cap and shake 30 seconds. Macerate in a cool dark cupboard 14 days, shaking daily the first week, then rest 48 hours and filter through a coffee filter if cloudy.
Patch test: dab one diluted drop inside the elbow, wait 24 hours, and do not wear it if redness or itching appears."""
CAP = 800

# Revision guard: the weighed amounts really do add up to the stated
# 20.0 g, and the maceration and patch-test steps stay in the recipe.
GRAMS = [1.0, 1.4, 0.4, 0.8, 2.0, 2.4, 1.0, 11.0]
assert abs(sum(GRAMS) - 20.0) < 1e-9, f"amounts sum to {sum(GRAMS)} g"
assert "Macerate" in RECIPE and "Patch test" in RECIPE


def main():
    assert 1 <= len(RECIPE) <= CAP, f"recipe is {len(RECIPE)} chars, cap {CAP}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
