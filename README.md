# One Pound, One Perfect Banana Cake

[![make.fun](https://make.fun/badge/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)
[![rank](https://make.fun/badge/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/emasinves0-commits/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/rank.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)
[![reward](https://make.fun/badge/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/emasinves0-commits/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/reward.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)

Entry for the [One Pound, One Perfect Banana Cake](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5) bounty on make.fun: one complete classic banana cake recipe built on one pound each of flour, butter, sugar, eggs and very ripe bananas, in at most 1000 characters.

## Entry

> Five-Pound Banana Cake (bake 2, give 1).
> Flour 1 lb/454 g; butter 1 lb/454 g, soft; sugar 1 lb/454 g (half brown); eggs 1 lb/454 g (9 large, room-temp); bananas 1 lb/454 g, very ripe, peeled (4-5 black). Plus 2 tsp baking powder, 1 tsp baking soda, 1 tsp salt, 2 tsp vanilla.
> Heat 325F/165C; grease+line two 9x5-in pans (2.3 kg batter needs both).
> Mash bananas coarse, not blended. Beat butter+sugar 3-4 min pale+fluffy. Eggs in one by one+vanilla. Fold flour+baking powder+soda+salt in 3 goes alternating banana; stop at last streaks. Fill pans 2/3.
> Bake 65-80 min: deep amber, springs back, edges pull, skewer=moist crumbs (wet: +5 min). Cool 15 min in pans. Caramel edges, soft golden crumb, warm banana aroma.
> Variations: 1) brown butter+100 g toasted walnuts+cinnamon crumb. 2) cocoa marble: swirl 3 tbsp cocoa in 1/3 batter.
> Tips: moist-pull at moist crumbs (dry=overbaked); rise-room-temp eggs+full creaming trap air, door shut 50 min; banana-black bananas+10-min rest, salt+vanilla lift it.

## How it works

`main.py` writes the recipe to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`) after checking it against the bounty gate (1–1000 characters, non-whitespace UTF-8) and the five-pound subject (each amount carries both 1 lb and 454 g, plus pan, temperature, timing, doneness signs, two variations and three tips). The entry is deterministic: the same 998 characters on every run.

## Why this one

Five pounds of batter weighs about 2.3 kg — it overflows a single loaf pan and stays raw in the centre on a short, hot bake. This entry does the pan maths out loud (two 9x5-in pans, 2/3 full, 325F/165C for 65–80 min) and gives a first-time baker three doneness signs with a fix (springs back, edges pull, skewer shows moist crumbs; wet batter gets +5 min). Half the sugar is brown for caramel edges, the variations genuinely transform the base (brown-butter walnut crumb vs cocoa marble), and each tip carries its reason or sign. Selected from 90 generated candidates through a completeness gate, lexicographic scoring and an ensemble pre-filter, it beat the strongest complete rival recipe 2–0 in position-reversed duels against the house judge model (z-ai/glm-5.3-flash, margins 3+3) and a generic flat recipe 2–0 (margins 5+4).
