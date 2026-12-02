#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake — make.fun entry.

Writes one complete classic banana cake recipe (1 lb / 454 g each of
flour, butter, sugar, eggs and very ripe bananas, amounts in pounds and
grams, mixing and baking steps with times and temperatures, two
variations and three fail-proof tips) to /output/entry.txt.

No network, no model calls, no randomness, no wall clock: the same
text is produced on every run, so the replay matches the live run.
"""

import os

RECIPE = """ONE-POUND BANANA CAKE

1 lb (454 g) each: flour + 2 tsp baking powder; butter; sugar; eggs (8, beaten); ripe bananas (4, black-spotted), mashed; 1 tsp vanilla, pinch of salt.

1. Heat oven to 180C (350F). Grease and line a 23 cm tin.
2. Cream butter and sugar 4 min until pale.
3. Beat in eggs gradually, then vanilla.
4. Fold in flour mix, then banana; stop when no flour shows.
5. Bake 55-60 min until golden; a skewer comes out clean. Cool 10 min in tin, then on a rack.

Tender buttery crumb smelling of caramelised banana and vanilla, banana flavour deep in every bite.

VARIATIONS: (1) Choc chip - fold in 100 g dark chocolate chips. (2) Spiced walnut - add 1 tsp cinnamon, 1/2 tsp nutmeg, 80 g walnuts.

TIPS: (1) Moist crumb - use bananas nearly black; their sugars keep it damp for days. (2) Even rise - cream the full 4 min, don't open the oven before 45 min, or the centre sinks. (3) Banana flavour - mash with a fork, not a blender; lumps bake into pockets of intense banana."""


def main() -> None:
    """Write the recipe to /output/entry.txt (gate: 1-1000 chars, UTF-8)."""
    text = RECIPE.strip() + "\n"
    assert 1 <= len(RECIPE.strip()) <= 1000, len(RECIPE.strip())
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {path}: {len(RECIPE.strip())} chars")


if __name__ == "__main__":
    main()

