# Prompts · Lab 48 Halden

## Minimal

Use the ringing-type skill to make a headline that echoes until a button damps it.

## Recreate

Build a one-page site for Halden, a made-up maker of one-inch wool felt acoustic panels, felted and cut in Tacoma, Washington, as one HTML file with no build step: Tailwind v4 browser build, Lucide icons, Motion, a 12-column grid (8 on tablet, 4 on phone) with a G key that toggles a column overlay.

- Face: Anybody from Google Fonts, variable `wdth` and `wght`. Wall `#ebe7df`, page `#f5f3ee`, ink `#1f1e1c`.
- Hero: "Hear yourself think." at poster size, running edge to edge (the page's one grid break), two lines when it fits and three when it does not. Every letter's weight and width ride a travelling wave, with three ghost copies behind each letter reading the same wave later and fading by `exp(-6.91 * 0.09k / rt)`.
- Under it: "Wool felt panels for small rooms that ring." A two-button control, "Bare walls" and "Six panels up". Six felt swatches: Oat, Fog, Sage, Clay, Heather, Lake. A sentence: "Echo in a 12 by 14 ft office: 1.1 seconds."
- "Six panels up" lowers felt panels down the wall on the column grid (two on phone, four on tablet, six on desktop), the ghosts die out and the echo counts down to 0.4 seconds. A swatch recolors the panels and hangs them.
- Sections: the six felts as tall color chips with one line each; The Panel, 24 by 48 in, $189, and The Room Set, six panels, $1,040, each with "Add to bag" that counts in the nav; a table of rooms (home office, podcast closet, twelve-seat café) with panel counts and echo before and after; the showroom, hours and a free swatch envelope.
- Footer: only "Built by Lupo" linked to https://humanlup.com.
- Reduced motion: no loop, the control still works. Pause the loop off screen. Controls 44 px or more.

## Remix

Keep the mechanism (letters on a variable font riding one wave, ghost copies that read the wave later and fade by a decay you control with one number), and change the subject. Ideas: a radio station whose call sign drifts off frequency until you tune it in; a hearing clinic where the headline blurs and doubles until you pick a hearing aid; a gym where the headline pounds with the bass until you press "Cool down". Pick a new made-up brand with its own palette and a different variable face with `wdth` and `wght` axes. One ringing headline, everything else still.
