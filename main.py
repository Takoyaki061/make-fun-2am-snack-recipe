"""The 2 AM Three-Ingredient Snack Recipe Contest.

Writes one short three-ingredient midnight snack recipe (600 characters
or fewer) to /output/entry.txt.
"""

import os

RECIPE = (
    "2 AM Crispy Peanut-Banana Tortilla\n"
    "Ingredients: 1 flour tortilla, 2 spoonfuls of peanut butter, "
    "1 ripe banana.\n"
    "Spread the peanut butter over the tortilla. Slice the banana on top, "
    "fold it in half, and press it in a dry hot pan for about a minute "
    "per side, until the tortilla is crisp and golden and the banana "
    "turns soft and jammy. Let it sit 30 seconds so the peanut butter "
    "sets, then eat it folded, standing in the kitchen light: crunchy, "
    "salty, sweet, warm — three ingredients, one pan, no dishes worth "
    "mentioning."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 600, len(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
