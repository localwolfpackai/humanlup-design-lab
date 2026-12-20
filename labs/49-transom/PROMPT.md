# Prompts · Lab 49 Transom

## Minimal

Use the roller-reveal skill to turn a sentence about a room into one paint color and roll it onto the hero wall.

## Recreate

Build a one-page site for Transom, a made-up paint maker in Providence, Rhode Island that mixes one color from a sentence about your room, as one HTML file with no build step: Tailwind v4 browser build, Lucide icons, Motion, a 12-column grid (8 on tablet, 4 on phone) with a G key that toggles a column overlay.

- Face: Bricolage Grotesque from Google Fonts, condensed (`wdth` 78) and bold for the headline. Page `#f3efe7`, ink `#1d1b18`, oxide `#a8401c` for focus rings.
- Hero: a full-bleed wall (the page's one grid break) drawn on a canvas, starting as primer `#ebe7df`. On it, "Mixed for your light." at poster size, bottom left, and "One color, mixed in Providence from what you say about the room. Samples ship in two days." On the right, an order card: a textarea labelled "Tell us about the room" holding "West kitchen, terracotta floor, dinners with friends.", a "Mix it" button with a paint roller icon, then a paint chip with its name, "No. 797, LRV 49" and three short reasons, and "Sample, $9" and "Gallon, $72" buttons that count in the nav bag.
- The mix: an OKLCH rule set where words nudge lightness, chroma and hue (north warms, evenings deepen, oak pulls toward honey, named colors win), gamut fitting by chroma, and a guard that moves lightness until dark or light lettering reaches 4.6 to 1 against the wall as drawn (the color blended 12 percent toward white for light ink, toward black for dark ink).
- The moment: the wall is rolled in the new color one pass per grid column, alternating down and up, ragged edges, a wet sheen that dries over 1.5 s, a fine stipple. Ink flips at the halfway pass. A resize mid-roll rebuilds the passes and keeps going. It runs once a second after load and on every mix.
- Sections: "Mixed this week", six chips computed from six sentences that roll onto the wall when picked; "We read the room, not a fan deck." with four short paragraphs; "Live with it for three days first." with the sample pot and the gallon (Flat, Eggshell, Satin); "Or come to the counter." with the address, hours and phone.
- Footer: only "Built by Lupo" linked to https://humanlup.com.
- Reduced motion: no roll, the color lands at once. Controls 44 px or more.

## Remix

Keep the mechanism (a sentence becomes one color through readable rules, the color is rolled onto a full-bleed surface in passes that follow the column grid, wet then dry), and change the subject. Ideas: a plaster studio troweling a limewash wall in arcs; a hair color salon where the hero is a swatch rail that gets dyed strand by strand; a tile maker whose wall is laid course by course. Pick a new made-up brand with its own palette and face, its own rule set, and a different stroke shape. One wall, everything else still.
