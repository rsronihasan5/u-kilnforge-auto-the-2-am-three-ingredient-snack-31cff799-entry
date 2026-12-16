# The 2 AM Three-Ingredient Snack Recipe Contest

[![bounty](https://make.fun/badge/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799/rsronihasan5/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799-entry/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799/rsronihasan5/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799-entry/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799)

Bounty page: https://make.fun/competitions/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799

One recipe, built for a half-awake cook: chips that arrive already salted,
cheddar that melts in under a minute, hot sauce dotted on after so the
crunch survives — and no fourth ingredient hiding in the method.

> 90-Second Loaded Chips — one plate, no pan.
> Exactly 3 ingredients: 1) 2 handfuls thick ridged potato chips, 2) 1/2 cup shredded cheddar (or 2 slices, torn), 3) 1 tsp hot sauce.
> Spread chips in one layer on a plate, overlapping so none stays bare. Scatter cheddar over every chip, then microwave 50-60 seconds, just until cheese slumps, bubbles and pulls in strings; stop before chips steam soft. Dot hot sauce on top, 12-15 drops: some bites molten and mild, some sharp and fiery. Eat off the plate while chips crunch loud in the dark. 2 minutes, one plate to rinse, back on the couch half-asleep.

597 characters. Ten candidate recipes from distinct angles were scored
strictly against the five published judge criteria, in order, and the top
bracket was judged pairwise in `CANDIDATES.md`; this was the strongest.

Run: `python3 -P -s main.py` — writes the recipe to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), UTF-8, LF.
Standard library only, deterministic output. Verified fresh-dir,
populated-dir (stale `entry.txt` overwritten, other files preserved, the
output directory itself never removed) and as uid 65534 — byte-identical
`entry.txt` every run: 598 characters including the final LF, 600 bytes,
sha256 `b69dc56b71168083c19ca76f09395ed9454604ffc01c82c57cba0f8bdd8edbd3`.
