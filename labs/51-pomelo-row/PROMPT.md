# Prompts · Lab 51 Pomelo Row

## Minimal

Use the season-weight skill to set a board of seasonal items whose weight and color ripen as you drag through the year.

## Recreate

Build a one-page site for Pomelo Row, a made-up weekly produce box from San Diego County that packs only what is peaking, as one HTML file with no build step: Tailwind v4 browser build, Lucide icons, Motion, a 12-column grid (8 on tablet, 4 on phone) with a G key that toggles a column overlay.

- Faces: Big Shoulders Display (variable weight 100 to 900) for the board and headings, Figtree for text. Paper `#f3ecdf`, ink `#1f1c17`, leaf green `#28563a` for buttons, pomelo pink `#f1b9ab` for the slider thumb.
- Hero: "Only what's peaking." with "A box of San Diego County produce, packed every Thursday with whatever is at its best that week. If it isn't peaking, it waits." and a one-line note for the month. Under it a month rail: a range input with a 44 px pink thumb over twelve month buttons, one per desktop column. On phones, letter ticks and Previous and Next buttons.
- The board, the page's one grid break: 34 produce names (Pomelos, Navels, Tangerines, Cherimoyas, Kale ... Pomegranates, Persimmons), ordered by when they peak, in columns ruled by hairlines, sized so "Reed avocados" fits a column at full weight. Each name has its own produce color.
- Ripeness: out 0, last call 0.34, just in 0.46, in season 0.66, peak 1, blended between months with smoothstep. Each name gets `--r`; CSS sets `font-weight: calc(100 + 800 * var(--r))` and mixes its color with a faint paper tone.
- The moment: on load the year turns from January to this month in about four seconds. Dragging follows the hand; buttons and arrow keys tween with Motion.
- Below: "At the stand in December" with a count line and the items grouped by At its peak, Just in, In season, Last call; "How to pick them" with up to six items, each with Pick, Keep and Eat, rows aligned with subgrid; "Two sizes. Packed Thursday morning." with Half box $32 and Full box $54; "Thursday, three to seven." with the stand address, porch drop, Saturday hours and phone.
- Footer: only "Built by Lupo" linked to https://humanlup.com.
- Reduced motion: no intro and no tween. Controls 44 px or more.

## Remix

Keep the mechanism (a board of names in one variable face, each name's weight and color driven by where it sits in a repeating window, blended between steps, with a readable text twin below), and change the subject. Ideas: a flower farm's cutting calendar by week; a fish counter where species thicken by season and moon; a café menu that ripens through the hours of a day; a ski area whose runs fill in by snow depth. Pick a new made-up brand, a different variable face (a width axis instead of weight works too) and its own palette.
