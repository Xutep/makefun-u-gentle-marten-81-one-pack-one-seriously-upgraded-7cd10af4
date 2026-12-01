#!/usr/bin/env python3
"""Write the upgraded one-pack instant noodle recipe to /output/entry.txt.

Stdlib only, deterministic: the same text every run.
"""

import os

RECIPE = """MISO-BUTTER NOODLES (1 pack)

BROTH: 1 tsp white miso, 1 tsp butter, 1 grated garlic clove, 1 tsp chilli crisp, 1 tsp vinegar, 1/2 tsp sugar.
PROTEIN: 1 egg, 60 g sliced cooked chicken.
VEG: 2 spring onions, 1 handful spinach, 50 g frozen peas.
TOP: 1 tsp sesame seeds, extra chilli crisp.

1. Boil 500 ml water. Add egg; boil 6.5 min, then cool, peel, halve.
2. Stir in sachet, miso, garlic; whisk smooth.
3. Add noodles; cook 3 min, medium-high, lifting apart.
4. Add peas and spinach for the last 30 sec.
5. Off heat, stir in butter and vinegar until glossy.
6. Bowl it; top with egg, chicken, onions, sesame, chilli crisp. Eat at once.

VARIATIONS: (1) Spicy peanut: 1 tbsp peanut butter instead of butter, plus lime. (2) Veggie: 80 g fried mushrooms instead of chicken + 1 tsp soy sauce.

TIPS: (1) Cook noodles 30 sec under packet time; they finish in the broth. (2) Butter and vinegar go in off heat, keeping the broth silky. (3) Serve at once; sitting noodles drink the broth and go soggy.
"""


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, must be 1-1000"
    assert text.strip(), "entry must not be only whitespace"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
