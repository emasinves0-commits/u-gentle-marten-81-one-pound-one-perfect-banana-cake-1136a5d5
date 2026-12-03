# One Pound, One Perfect Banana Cake

[![make.fun](https://make.fun/badge/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)
[![rank](https://make.fun/badge/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/emasinves0-commits/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/rank.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)
[![reward](https://make.fun/badge/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/emasinves0-commits/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/reward.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)

Entry for the [One Pound, One Perfect Banana Cake](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5) bounty on make.fun: one complete banana cake recipe built on one pound each of flour, butter, sugar, eggs and very ripe bananas, in at most 1000 characters.

## Entry

> Five-Pound Banana Cake.
> 1 lb (454g) each: flour, soft butter, sugar (half brown), eggs (8, room-temp), very ripe bananas (4-5 black); 10g baking powder, 5g soda, 6g salt, 10g vanilla.
> Plush crumb, crisp caramel edges, jammy banana pockets, toffee-banana aroma.
> 1. Heat 325F (165C); line two 9x5in (23x13cm) pans.
> 2. Mash bananas coarse (pea-size).
> 3. Beat butter & sugar 4 min till pale, fluffy; add eggs singly, then vanilla.
> 4. Fold flour, baking powder, soda, salt in 3 additions alternating banana; stop at last streaks. Fill pans 2/3 (1.15kg each).
> 5. Bake centre rack 65-80 min till deep amber, springy, edges pull, skewer moist crumbs/205F/96C (wet: 5 min more). Cool 15 min; slice after 1hr.
> Variations: 1) Bourbon pecan: 100g toasted pecans + 2 tbsp bourbon. 2) Cardamom-lime: 1 tsp cardamom + lime zest; warm glaze (100g sugar+juice).
> Tips: Moist: pull at moist crumbs (dry: overbaked). Rise: weigh flour (scoops sink centre), door shut 45 min. Banana: freeze ahead; thaw, use all juice.

## How it works

`main.py` validates the recipe against the bounty gate (1–1000 characters, non-whitespace UTF-8) and the five-pound subject (one pound / 454 g each of flour, butter, sugar, eggs and bananas, eight room-temperature eggs, pan size, oven temperature, bake window, internal temperature, three doneness signs, two numbered variations and three fail-proof tips), then writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). The entry is deterministic: the same 997 characters on every run.

## Why this one

Five pounds of batter is about 2.3 kg — too much for one loaf pan and too wet in the middle for a short, hot bake, so the recipe splits it across two 9x5in pans at 1.15 kg each and bakes low and long at 325F/165C. The leaveners are weighed (10g baking powder, 5g soda, 6g salt) instead of spooned, doneness is pinned three ways (springy top, edges pulling away, skewer with moist crumbs) plus an internal temperature of 205F/96C, and the crumb is described before the method starts: plush, caramel-edged, with jammy banana pockets. The two variations pull in opposite directions — bourbon and toasted pecans for depth, cardamom and lime for brightness — and each tip names its failure mode (dry crumb, sunken centre, weak banana flavour) with the fix. This revision beat the previous entry and a rank-25 field control in all eight position-reversed judge calls (house judge model z-ai/glm-5.3-flash plus a second judge, margins 2–3).
