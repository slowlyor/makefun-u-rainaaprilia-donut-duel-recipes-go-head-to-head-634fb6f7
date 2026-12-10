#!/usr/bin/env python3
"""Write one classic fried yeast donut recipe to /output/entry.txt.

Standard library only, deterministic, no network. The recipe is a real,
workable fried yeast donut with a vanilla glaze, written for a beginner.
"""

import os

RECIPE = (
    "Vanilla-Glazed Yeast Donuts (makes 8)\n"
    "\n"
    "Ingredients: 350g plain flour, 7g instant yeast, 50g caster sugar, "
    "1 tsp salt, 180ml warm milk (40C), 1 egg, 40g soft butter, "
    "oil for frying. Glaze: 120g icing sugar, 2 tbsp milk, "
    "1 tsp vanilla extract.\n"
    "\n"
    "1. Mix flour, yeast, sugar and salt in a bowl. Stir in the warm milk "
    "and egg until a shaggy dough forms.\n"
    "2. Knead in the butter for 8 minutes until smooth and elastic "
    "(it should stretch thin without tearing).\n"
    "3. Cover and prove 1 hour in a warm place until doubled in size.\n"
    "4. Roll to 1cm thick, cut 8 rings, and prove 30 minutes more.\n"
    "5. Heat oil to 180C; test it with a scrap of dough, which should "
    "bubble and rise at once. Fry 2-3 donuts at a time, 60-90 seconds "
    "per side, until deep golden.\n"
    "6. Drain on paper towel for 2 minutes.\n"
    "7. Whisk the glaze until smooth, dip the warm donuts, and leave "
    "10 minutes to set. Eat the same day."
)


def main() -> None:
    text = RECIPE.strip() + "\n"
    if not 1 <= len(text) <= 1000:
        raise ValueError(
            "recipe must be 1-1000 characters, got %d" % len(text)
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
