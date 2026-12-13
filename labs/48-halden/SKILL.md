---
name: ringing-type
description: Make a headline that rings like a sound in a hard room, with echo ghosts behind every letter, and let one control damp it to still. Per-letter variable-font axes driven by a travelling wave; each ghost reads the same wave a moment later and fades by a real reverb decay. Use when a brand is about sound, quiet, noise, voice or a room, and the page needs one moment worth recording.
---

# Ringing type

## The brand (Lab 48, Halden)

- **Halden** makes one-inch wool felt panels for small rooms that echo: home offices, podcast closets, small cafés. Felted and cut in Tacoma, Washington. Showroom at 2214 Holloway Street, Thursday to Saturday, 10 to 5.
- **Customer:** someone who works in a hard little room and hears themselves twice on every call.
- **Products and prices:** The Panel, 24 by 48 in, $189. The Room Set, six panels with cleats and a paper template, $1,040. Free swatch envelope.
- **Felts:** Oat, Fog, Sage, Clay, Heather, Lake. All mid-light, so dark ink reads on every one of them and on the bare wall.
- **Voice:** plain, calm, a little dry. Short sentences. Numbers in sentences, never in tiles ("Echo in a 12 by 14 ft office: 1.1 seconds").
- **Look:** plaster wall `#ebe7df`, ink `#1f1e1c`, madder `#7a3420` only for focus. One face, Anybody (variable, `wdth` 50 to 150, `wght` 100 to 900), wide for headings, near normal for body.
- **The moment:** the headline "Hear yourself think." rings with three echo ghosts. "Six panels up" lowers felt panels down the wall on the column grid, the ghosts die out and the echo time counts down from 1.1 to 0.4 seconds.

## Use when

- The subject is sound, noise, quiet, voice, a room or an instrument, and you want type to carry it without a single image.
- You need one recordable before and after on the first screen: loud then calm, messy then settled.
- Not for body copy, long headlines (over about 25 characters) or anything a reader must scan while it moves.

## The technique

1. **Real text, drawn letters.** The `h1` keeps `aria-label` with the full sentence. Each visible line is `aria-hidden` and split into word spans, and each word into letter spans.
2. **One wave, sampled per letter.** Give every letter a position `x` (its centre over the viewport width, plus an offset per line so lines are out of step). Each frame:
   ```js
   const wave = (x, t) =>
     0.68 * Math.sin(2 * Math.PI * (1.15 * x - 0.85 * t)) +
     0.32 * Math.sin(2 * Math.PI * (2.6 * x - 1.6 * t + 0.3));
   ```
   Map `v = wave(x, t) * amp` to custom properties on the letter: `--wg = 560 + 300 v`, `--wd = 100 + 16 v`, `--dy = -0.035 v em`. CSS reads them in `font-variation-settings: "wdth" var(--wd), "wght" var(--wg)` and `transform: translateY(var(--dy))`. Write custom properties, not `style.fontVariationSettings`, so one rule owns the axes.
3. **Ghosts are the same wave, later.** Inside each letter span, add three absolutely positioned copies of the glyph (`left: 0; top: 0`). Ghost `k` reads `wave(x, t - 0.22 k)` and fades by a real decay: `gain = exp(-6.91 * 0.09 k / rt)`, where `rt` is the echo time in seconds (6.91 is ln 1000, the 60 dB drop). Opacity `0.34 * gain`, nudged right by `0.045 k * gain em`. Ghosts sit inside the letter, so wrapping and layout only ever follow the real letters.
4. **One number drives it.** `rt` eases toward the target (`1.1` bare, `0.4` damped) with `rt += (target - rt) * (1 - exp(-dt / 0.38))`. The same value sets ghost gain, the wave amplitude (`amp = 0.12 + 0.88 * loudness`) and the number shown on the page. The control changes the target; everything else follows.
5. **Fit, then wrap.** Measure the first line once at rest, in em (last letter's right minus first letter's left, over font size). On resize, stack its words onto separate lines when `emWide * fontSize * 1.05` is wider than the heading. Swell needs that 5 percent.
6. **The panels** are plain blocks in the page's column grid (`grid-column: span 2`), lowered with `clip-path: inset(0 0 100% 0)` to `inset(0)`, 900 ms on `cubic-bezier(.16, 1, .3, 1)`, 70 ms stagger. Two on phone, four on tablet, six on desktop.

## Rules

- One ringing headline per page, at the poster size. Everything else on the page stays still.
- Pick a variable font with both `wdth` and `wght` axes and a wide range. Static fonts will snap between instances.
- Keep the ink readable on the wall and on every felt: 4.5:1 or better in both states.
- Pause the loop when the hero is off screen (`IntersectionObserver`) and when the tab is hidden.
- Reduced motion: no loop. Letters sit at rest, ghosts hold their state's opacity, the number jumps. The control still works.
- Announce the state change once through a polite live region ("Echo 0.4 seconds."), never every frame.
- No lab words on the page. The brand gives the hint ("Six panels up"), not "try this".

## Checks

- Real browser at 390 and 1440: console clean, no sideways scroll, every control 44 px or more.
- Click the damp control: ghost opacity falls (0.19 to about 0.07 for the first ghost), the number reaches the target, the panels reach `inset(0)`.
- Resize from 1440 to 1024 to 390: the headline goes from two lines to three without clipping a letter.
- Reduced motion: axes stay at 560 and 100, the control still changes the state and the number.
- Press G: the column overlay shows the panels sitting on the grid.
