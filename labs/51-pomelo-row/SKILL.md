---
name: season-weight
description: Set a list of names in one variable typeface and drive each name's weight and color from where it sits in a cyclic window (months of a season, hours of a day, days of a run). Ripeness eases between whole steps, so dragging a slider through the year moves a wave of color and weight across the board. Use when a brand sells something that comes and goes on a calendar (produce, flowers, fish, menus, tides, opening hours) and the page needs one moment worth recording.
---

# Season weight

## The brand (Lab 51, Pomelo Row)

- **Pomelo Row** packs a weekly box of San Diego County produce on Thursday morning with whatever is at its peak that week. If it isn't peaking, it waits. The stand is at 418 Calla Lane, North Park, under the pomelo tree.
- **Customer:** households who love the Saturday markets and can't get to them. They want someone to choose for them and tell them how to pick, keep and eat it.
- **Products and prices:** Half box, $32 a week (six to eight kinds, for two). Full box, $54 a week (ten to fourteen kinds, for four or one serious cook). Porch drop $6 south of the 52. Flowers $12 when they're in. Skip any week by Monday noon.
- **Voice:** a grower at the stall. Short, dry, specific. "Eat them in the car." "Wrinkled is ripe." Every item gets Pick, Keep and Eat in one line each.
- **Look:** market paper `#f3ecdf`, stall ink `#1f1c17`, leaf green `#28563a` for buttons, pomelo pink `#f1b9ab` for the slider thumb and the mark. Big Shoulders Display (variable weight 100 to 900) for the board and headings, Figtree for text. Each of the 34 items owns a produce color, every one at least 3.4 to 1 on the paper at full ripeness.
- **The moment:** a full-bleed board of 34 produce names. On load the year turns from January to this month in about four seconds. Names coming into season thicken from hairline to black and fill with their own color; names going out thin and fade to the paper. Drag the month rail and the wave follows your hand.

## Use when

- The product changes with a calendar and the list itself is the picture: what's in, what's at its best, what's leaving.
- You want color without photos. The names carry the produce colors, so nothing is drawn.
- Not for lists over about 40 items or names longer than about 14 characters; the type gets too small to be the hero.

## The technique

1. **Data.** Each item has `months` (ordered, 1 to 12, may wrap the year: `[11, 12, 1, 2]`), `peak` (a subset), a color and its copy. Order the board by when each item peaks, so the wave travels down the columns as the year turns.
2. **Status per whole month.** Not in `months`: out. In `peak`: peak. First month: just in. Last month: last call. Otherwise: in season.
3. **Ripeness per status.** peak 1, in 0.66, just in 0.46, last call 0.34, out 0. Tune these four numbers to change the feel; keep peak alone at 1.
4. **Continuous position.** The slider value `s` runs 0 (January) to 11 (December) with step 0.01. Ripeness at `s` is the two neighbouring months blended with smoothstep: `r = r(a) * (1 - f) + r(b) * f`, `a = floor(s)`, `b = a + 1`, `f = smooth(s - a)`. Smoothstep holds each month a moment before the next arrives, so a slow drag reads as months, not mush.
5. **One CSS variable per name.** Write only `--r` from script. CSS does the rest:
   - `font-weight: calc(100 + 800 * var(--r))`
   - `color: color-mix(in oklch, var(--c) calc(var(--r) * 100%), var(--color-faint))`
   The browser interpolates the variable font, so one property write per name per frame is the whole render loop.
6. **Fit at full weight.** Width grows with weight. Measure the longest name at weight 900 (Reed avocados is 5.7 em in Big Shoulders) and size the board from its container so that name fits a column: `font-size: min(var(--text-headline), calc((100cqi - 2 * pad - (n - 1) * gap) / n / 5.9))`. Then nothing reflows while the wave moves, because each name sits alone on its line.
7. **Tweening between months.** Buttons, arrow keys and slider release tween `s` with Motion (`animate(from, to, { onUpdate: paint })`), 0.35 s plus 0.14 s a month, capped at 1.6 s. Dragging stops any tween and paints directly.
8. **Rail on the grid.** At desktop the 12 month buttons sit one per column with the page gutters between them. The range input runs from the middle of January's column to the middle of December's: `--cell: calc((100% - 11 * gutter) / 12)`, `margin-inline-start: calc(var(--cell) / 2 - 22px)`, `width: calc(100% - var(--cell) + 44px)` for a 44 px thumb.
9. **Readable twin.** The board is `aria-hidden`. Below it, the same month is written out as text: a count line, the items grouped by status, and Pick, Keep, Eat for up to six items. Those update when a tween ends or a drag is released, and a polite live region says the month and the count once.

## Rules

- The board is the page's only grid break: edge to edge, ruled top and bottom.
- No drawn fruit, no photos standing in. The names are the picture.
- Every item color passes 3 to 1 on the paper at full ripeness. Faded names are decoration; the text list below carries the meaning.
- Reduced motion: no intro, no tween. The month lands at once and every control still works.
- The intro plays once, January to this month, and never loops. Nothing moves at rest.
- No lab words on the page. The brand gives the hint ("Jump to a month").

## Checks

- Real browser at 1440, 1024, 800, 640, 390, 360: every name at weight 900 fits its column, no sideways scroll, console clean.
- Load: the slider runs 0 to the current month in about four seconds; January shows citrus, greens and cherimoyas dark; August shows stone fruit, tomatoes, figs and grapes dark.
- Drag from March to August: weights change mid-drag, the live region stays quiet until release, then reads "August. 19 kinds at the stand. 17 at their peak, 1 just in and 1 on last call."
- Arrow keys on the slider move one month. Home and End go to January and December.
- Press G: at 1440 the twelve month buttons match the twelve columns to the pixel.
- Reduced motion: the current month is shown at load with no animation; Previous and Next change it at once.
