---
name: roller-reveal
description: Turn a sentence into one color with a readable rule set, then roll it onto a full-bleed wall in roller passes that follow the page's column grid. A small OKLCH lexicon (words nudge lightness, chroma and hue, each with a plain reason), gamut fitting, a lettering-contrast guard, and a canvas reveal with ragged edges, a wet sheen that dries and a nap stipple. Use when a brand sells color, finish or surface (paint, plaster, dye, tile, cosmetics) and the page needs one moment worth recording.
---

# Roller reveal

## The brand (Lab 49, Transom)

- **Transom** mixes one paint color from a sentence about a room: which way it faces, when you use it, what is already in it. Mixed to order in Providence, Rhode Island. Counter at 61 Fennick Street, Wednesday to Sunday, 9 to 5.
- **Customer:** someone repainting one room who has stood in front of three thousand chips and still cannot pick.
- **Products and prices:** Sample pot, 8 oz, $9. Gallon, $72, in Flat, Eggshell or Satin. First sample free at the counter.
- **Voice:** plain and warm, specific about light and hours. Every color comes with its reasons in one short line each ("North light runs blue, so we warmed it."). Numbers live in sentences.
- **Look:** primer paper `#f3efe7`, can-lid black `#1d1b18`, oxide `#a8401c` for focus only. One face, Bricolage Grotesque, condensed (`wdth` 78) and heavy for the headline, text optical size for body. The wall color is live and owns the first screen.
- **The moment:** "Mixed for your light." sits on a bare primer wall. A second after load, or on "Mix it", the wall is rolled in the new color, one pass per grid column, alternating down and up, ragged at the edges, glossy while wet, then dry. The chip on the order card fills in with the name, number, LRV and the three reasons.

## Use when

- The product is a color or a surface and you want the page itself to become it.
- You want a recordable before and after that ties to the grid (press G during the roll and the passes line up with the columns).
- Not for photos or anything with detail that a solid fill would hide. One wall per page.

## The technique

1. **Sentence to color, with reasons.** Start from a base in OKLCH (`L .84, C .026, h 80`, weight .5). Each rule is `{ re, L, C, h, w, cmin, why, mod | noun }`. For every rule whose regex matches, add `L` and `C`, and add `w * (cos h, sin h)` to a hue vector. Hue is `atan2` of the vector, so pulls blend instead of fighting; named colors (`sage`, `navy`) get `w: 3` and a chroma floor `cmin` so they win. Clamp `L` to .26 to .95 and `C` to .008 to .17.
2. **Rules a painter would agree with.** Orientation (north warms, south and west cool), time (mornings lighter, evenings deeper and warmer), materials (oak toward honey, brick toward clay, plants toward green, water toward blue), room (halls lighter, studies quieter), mood (moody drops `L` .2, bold adds `C` .06). Rank hits by `w + 6|L| + 12|C|`; the top three `why` lines go on the chip, the top `mod` and `noun` make the name ("Evening Clay", "North Oak"). No noun matched: name by hue family (Clay, Straw, Fern, Harbor, Heather) or by lightness for near-greys (Plaster, Putty, Flint).
3. **Fit the gamut, keep the lightness.** Convert OKLCH to linear sRGB; if any channel leaves 0 to 1, bisect chroma down (20 steps) at the same `L` and `h`.
4. **Guard the lettering against the wall as drawn.** The finish in step 8 lightens the top left and darkens the bottom right, so test the worst case for each ink, not the flat color: blend the color's sRGB channels 12 percent toward white (10 for the wash, 2 for the stipple's average) and check light ink against that; blend 12 percent toward black and check dark ink against that. While neither reaches 4.6, step `L` .006 away from the middle (up if `L` ≥ .6, down otherwise) and refit. Pick the ink with the better worst case and set it as `--on-wall`. Every color can carry type anywhere on the wall.
5. **Bands from the live grid.** Put an invisible copy of the column grid inside the wall (`.wall-cols`, same `hl-grid`, 12, 8 or 4 spans by breakpoint). Each pass runs from a column's left minus half a gutter to its right plus half a gutter, plus 3 px overlap; the first and last run to the wall edges.
6. **One pass.** For band `i`: delay `i * 105 ms`, duration 560 ms, ease in out, `down` when `i` is even. Build a polygon: left and right edges sampled every 24 px with smoothed noise (±4 px), the leading edge as 11 points with ±9 px noise plus a 6 px bulge in the middle. Fill with the new color.
7. **Wet, then dry.** Clip to the band and lay a horizontal gradient (white 2, 16, 4 percent, black 6 percent) whose alpha falls to zero over 1.5 s after the pass lands. The thin unpainted slivers between passes close as the next band overlaps.
8. **Finish every frame** with a diagonal light gradient (white 10 percent top left to black 10 percent bottom right) and a 160 px stipple pattern of black and white pixels under 6 percent alpha, so the wall reads as paint, not a flat fill.
9. **Hand-off.** Flip the ink when half the passes are down (the headline sits in the first columns). When the last sheen is gone, the new color becomes the wall and the loop stops: nothing animates at rest.

## Rules

- One wall, edge to edge, as the page's single grid break. Everything else stays on the grid.
- No drawn roller, brush or hand. The paint edge is the only actor.
- Colors on the page are computed by the same function the visitor uses; the "mixed this week" chips are real outputs, not hand-picked hexes.
- Reduced motion: no roll. The wall, ink and chip change at once.
- Announce the result once in a polite live region ("Mixed Deep Walnut, number 758. ..."), never per frame.
- On resize mid-roll, rebuild the bands for the new size and keep the clock running. On phones the card sits on the wall, so new reasons on the chip change the wall's height mid-roll; landing the color there cuts the moment short.
- No lab words on the page. The brand gives the hint ("Pick one to see it on the wall").

## Checks

- Real browser at 390 and 1440: console clean, no sideways scroll, every control 44 px or more.
- Load: the wall goes from primer `#ebe7df` to Evening Clay `#dbb190`, ink stays dark. Pick "Deep Walnut": wall `#604b38`, ink flips to `#f7f3ec`, headline readable at the end.
- Contrast on the drawn wall: average the canvas pixels behind the wordmark, nav, bag, headline and lead and compare with the ink. 16 mid and dark sentences at 390 and 1440: lowest 5.01.
- Press G during a roll: each pass covers one column plus its gutters (12, 8, 4 passes).
- Reduced motion: the first color is on the wall with no animation and the control still works.
