#!/usr/bin/env python3
"""Banana cake entry writer for the One Pound, One Perfect Banana Cake bounty.

The program emits one fixed recipe (997 characters) to entry.txt inside
$MAKEFUN_OUTPUT_DIR, falling back to /output when the variable is unset.
Before anything is written, the recipe is validated against the bounty
gate (UTF-8 text, 1..1000 characters, not whitespace-only) and against
the five-pound subject: one pound (454 g) each of flour, butter, sugar,
eggs and very ripe bananas, with the egg count pinned at eight. Any
failed rule aborts the run with a message on stderr and exit code 1.
The output is byte-for-byte identical on every run: no clock, no random
source, no network, no input files.
"""
import os
import sys
from pathlib import Path

RECIPE = """Five-Pound Banana Cake.
1 lb (454g) each: flour, soft butter, sugar (half brown), eggs (8, room-temp), very ripe bananas (4-5 black); 10g baking powder, 5g soda, 6g salt, 10g vanilla.
Plush crumb, crisp caramel edges, jammy banana pockets, toffee-banana aroma.
1. Heat 325F (165C); line two 9x5in (23x13cm) pans.
2. Mash bananas coarse (pea-size).
3. Beat butter & sugar 4 min till pale, fluffy; add eggs singly, then vanilla.
4. Fold flour, baking powder, soda, salt in 3 additions alternating banana; stop at last streaks. Fill pans 2/3 (1.15kg each).
5. Bake centre rack 65-80 min till deep amber, springy, edges pull, skewer moist crumbs/205F/96C (wet: 5 min more). Cool 15 min; slice after 1hr.
Variations: 1) Bourbon pecan: 100g toasted pecans + 2 tbsp bourbon. 2) Cardamom-lime: 1 tsp cardamom + lime zest; warm glaze (100g sugar+juice).
Tips: Moist: pull at moist crumbs (dry: overbaked). Rise: weigh flour (scoops sink centre), door shut 45 min. Banana: freeze ahead; thaw, use all juice."""

SUBJECTS = ("flour", "butter", "sugar", "eggs", "bananas")
BAKE_MARKERS = ("325f (165c)", "9x5in", "65-80 min", "skewer", "205f/96c")
DONENESS_SIGNS = ("springy", "edges pull", "moist crumbs")
VARIATION_TAGS = ("1) bourbon pecan", "2) cardamom-lime")
TIP_TAGS = ("moist:", "rise:", "banana:")
MIN_CHARS = 1
MAX_CHARS = 1000
OUTPUT_NAME = "entry.txt"


def validate(recipe):
    """Return a list of gate violations; an empty list means shippable."""
    faults = []
    if not MIN_CHARS <= len(recipe) <= MAX_CHARS:
        faults.append("length %d outside %d..%d characters"
                      % (len(recipe), MIN_CHARS, MAX_CHARS))
    if not recipe.strip():
        faults.append("recipe is white space only")
    try:
        recipe.encode("utf-8")
    except UnicodeEncodeError as exc:
        faults.append("recipe is not encodable as UTF-8: %s" % exc)
    low = recipe.lower()
    for subject in SUBJECTS:
        if subject not in low:
            faults.append("five-pound subject missing: %s" % subject)
    if "1 lb (454g) each" not in low:
        faults.append("the one-pound-each declaration is missing")
    if "eggs (8, room-temp)" not in low:
        faults.append("egg count must stay at eight, room temperature")
    for marker in BAKE_MARKERS:
        if marker not in low:
            faults.append("required bake element missing: %s" % marker)
    for sign in DONENESS_SIGNS:
        if sign not in low:
            faults.append("doneness sign missing: %s" % sign)
    for tag in VARIATION_TAGS:
        if tag not in low:
            faults.append("numbered variation missing: %s" % tag)
    for tag in TIP_TAGS:
        if tag not in low:
            faults.append("fail-proof tip missing: %s" % tag)
    return faults


def main():
    faults = validate(RECIPE)
    if faults:
        for fault in faults:
            print("recipe check failed: " + fault, file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / OUTPUT_NAME).write_text(RECIPE, encoding="utf-8", newline="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
