#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake — writes the entry recipe to entry.txt.

The bounty gate accepts UTF-8 text of 1 to 1000 characters that is not only
white space. This program holds the recipe as a fixed string, checks it
against that gate plus the five-pound subject (one pound / 454 g each of
flour, butter, sugar, eggs and very ripe bananas), and writes it unchanged
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt). The run is
deterministic: the same bytes on every run, no network, no clock, no input.
"""
import os
import sys

ENTRY = """Five-Pound Banana Cake (bake 2, give 1).
Flour 1 lb/454 g; butter 1 lb/454 g, soft; sugar 1 lb/454 g (half brown); eggs 1 lb/454 g (9 large, room-temp); bananas 1 lb/454 g, very ripe, peeled (4-5 black). Plus 2 tsp baking powder, 1 tsp baking soda, 1 tsp salt, 2 tsp vanilla.
Heat 325F/165C; grease+line two 9x5-in pans (2.3 kg batter needs both).
Mash bananas coarse, not blended. Beat butter+sugar 3-4 min pale+fluffy. Eggs in one by one+vanilla. Fold flour+baking powder+soda+salt in 3 goes alternating banana; stop at last streaks. Fill pans 2/3.
Bake 65-80 min: deep amber, springs back, edges pull, skewer=moist crumbs (wet: +5 min). Cool 15 min in pans. Caramel edges, soft golden crumb, warm banana aroma.
Variations: 1) brown butter+100 g toasted walnuts+cinnamon crumb. 2) cocoa marble: swirl 3 tbsp cocoa in 1/3 batter.
Tips: moist-pull at moist crumbs (dry=overbaked); rise-room-temp eggs+full creaming trap air, door shut 50 min; banana-black bananas+10-min rest, salt+vanilla lift it."""

FIVE = ("flour", "butter", "sugar", "eggs", "bananas")


def check(text):
    """Fail loudly before writing anything if the entry breaks the gate."""
    problems = []
    if not 1 <= len(text) <= 1000:
        problems.append("length %d outside 1..1000 characters" % len(text))
    if not text.strip():
        problems.append("entry is white space only")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append("entry is not encodable as UTF-8: %s" % exc)
    low = text.lower()
    for name in FIVE:
        if name not in low:
            problems.append("five-pound subject missing: %s" % name)
    if low.count("454 g") < 5:
        problems.append("each of the five amounts must carry 454 g")
    if low.count("1 lb") < 5:
        problems.append("each of the five amounts must carry 1 lb")
    for marker in ("325f/165c", "9x5-in", "65-80 min", "skewer",
                   "variations:", "tips:"):
        if marker not in low:
            problems.append("required recipe element missing: %s" % marker)
    # Judge criteria 4 and 5: two distinct variations, three tips that
    # between them cover a moist crumb, an even rise and banana flavour.
    if "1) brown butter" not in low or "2) cocoa marble" not in low:
        problems.append("two numbered variations are required")
    for tip in ("moist-", "rise-", "banana-"):
        if tip not in low:
            problems.append("fail-proof tip missing: %s" % tip)
    # Beginner doneness signs (criterion 2): never a single vague cue.
    for sign in ("springs back", "edges pull", "moist crumbs"):
        if sign not in low:
            problems.append("doneness sign missing: %s" % sign)
    return problems


def main():
    problems = check(ENTRY)
    if problems:
        for problem in problems:
            print("entry check failed: " + problem, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
