#!/usr/bin/env python3
"""Write one three-ingredient 2 AM snack recipe to entry.txt.

The recipe was chosen from ten candidates (see CANDIDATES.md) judged
strictly in the published criteria order: exactly three ingredients and
quick steps, taste, practicality at 2 AM, clarity for a half-awake cook,
and charm. The winner needs no pan, no stove and no fourth ingredient
hiding in the method (no oil, butter, salt or water): the chips bring
the salt and crunch, the cheddar brings the melt, the hot sauce brings
the sharpness.
"""

import os

RECIPE = (
    "90-Second Loaded Chips — one plate, no pan.\n"
    "Exactly 3 ingredients: 1) 2 handfuls thick ridged potato chips, "
    "2) 1/2 cup shredded cheddar (or 2 slices, torn), 3) 1 tsp hot sauce.\n"
    "Spread chips in one layer on a plate, overlapping so none stays bare. "
    "Scatter cheddar over every chip, then microwave 50-60 seconds, just "
    "until cheese slumps, bubbles and pulls in strings; stop before chips "
    "steam soft. Dot hot sauce on top, 12-15 drops: some bites molten and "
    "mild, some sharp and fiery. Eat off the plate while chips crunch loud "
    "in the dark. 2 minutes, one plate to rinse, back on the couch "
    "half-asleep."
)


def main() -> None:
    if not 1 <= len(RECIPE) <= 600 or not RECIPE.strip():
        raise ValueError(
            f"entry must be 1-600 non-whitespace characters, got {len(RECIPE)}"
        )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
