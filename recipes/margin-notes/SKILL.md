---
name: margin-notes
description: Put short notes on words in running text. On a wide screen each note sets in the page's margin columns, joined to its word by one line that runs from under the word, through the leading, along the gutter and under the note's title. On a phone or tablet the note opens in place under its paragraph. Works by tap, click and keyboard, never by hover alone. Use for menus, spec sheets, product copy, case studies and anything with words a reader may not know.
---

# Margin notes

A recipe, not a Lab. `index.html` beside this file is a bare demo on the HumanLup Labs shared base: one paragraph pair, five notes, no brand.

## Use when

- Running text has a few words a reader may not know (a menu's "autolyse", a spec's "half-canvas", a case study's client jargon) and you want the answer next to the word, not in a tooltip or a glossary at the bottom.
- The page sits on a 12-column grid with room for a margin: prose in columns 1 to 7, notes in 9 to 12, column 8 for the lines to turn in.
- Not for long notes (keep each under about 40 words), more than one note per short line, or text people must scan quickly. Not as a hover tooltip: hover never opens a note.

## The technique

1. **The word is a button.** Wrap it: `<button class="mn-ref" aria-expanded="false" aria-controls="n-id"><span class="mn-word">levain</span></button>`. Make it `display: inline-block` with `padding: 12px 2px` and `margin: -12px -2px`. The finger gets 44 px or more and the line of text gets no extra height. Add `white-space: nowrap`, and use `font: inherit` and `line-height: inherit` so it sets like the words around it.
2. **The note comes right after its paragraph** in the DOM: `<aside class="mn-note" id="n-id" aria-labelledby="t-id" data-open="false" inert>`. Reading order stays right on every screen. A closed note is `inert`, so Tab skips it.
3. **Narrow screens, CSS only.** The aside is a one-row grid, `grid-template-rows: 0fr` to `1fr`, with `min-height: 0; overflow: hidden` on its child. `visibility` switches with a 280 ms delay on close, so screen readers and Tab never reach a collapsed note. Mark the note with a 2 px inset left rule in the accent.
4. **Wide screens: one empty rail.** Put an empty `aria-hidden` div at `lg:col-start-9 lg:col-span-4` in the same grid row as the prose. Measure it and set `--mn-x` and `--mn-w` on the article, which is `position: relative`. Each note is `position: absolute; left: var(--mn-x); width: var(--mn-w)`. The rail is the only place the margin is defined, so the notes stay on the grid at every width.
5. **Line the note up with its word.** Its top is the word's line box bottom (button bottom minus 12 px), minus the height of the note's title line. That puts the bottom of the title on the same line as the bottom of the word.
6. **Stack without overlap.** Sort open notes by where they want to sit. Each one sits at `max(want, previous bottom + 16)`. Closed notes wait at their own spot, so a note opens beside its word unless a neighbour is in the way. Set the article's `min-height` to the lowest note's bottom.
7. **The line.** One `<path pathLength="1">` per note in an `aria-hidden` SVG laid over the article. Its path starts at the word's left edge on the line box bottom, which is the middle of the leading, so it runs under the word and between the lines. It goes right to a turn point in the gutter, down with 8 px rounded corners, then right under the note's title to the title's width. With no vertical drop it is one straight line from word to title. Hide the word's own underline while it is open, so the drawn line takes its place.
8. **Lines never cross.** Give each open note its own turn point, from the right edge of the gutter (rail left minus 20 px) stepping left 10 px per note, top to bottom. Lower notes turn further left. A line's lower run starts right of every later line's turn, and its upper run stops left of every earlier line's turn.
9. **Draw, then set.** The path uses `stroke-dasharray: 1`. It goes from `stroke-dashoffset: 1` to `0` over 420 ms on `cubic-bezier(.16, 1, .3, 1)`. The note fades and slides 8 px in from the left after a 260 ms delay, so the line arrives first. On close the line retracts in 200 ms and the note fades at once.
10. **Neighbours glide.** When a note opens above others and pushes them down, ease each note's drawn top toward its target with `cy += (ty - cy) * (1 - exp(-dt / 0.09))` in one `requestAnimationFrame` loop. Redraw its path every frame and stop the loop when everything is within half a pixel.
11. **Keep it current.** Lay out again from a `ResizeObserver` on the text block, on `document.fonts.ready`, and when the 1024 px query changes. On a resize, set every note straight to its new place (drawn top equals target) and redraw. Gliding is only for a neighbour opening, and a stale drawn top makes notes overlap when the margin narrows. State lives in `data-open` and `aria-expanded`, so it survives a switch between phone and desktop.

## Rules

- Tap, click, Enter and Space open and close a note. Every note also has a 44 px close button that sends focus back to its word. Escape closes the latest note, and moves focus back only if focus was inside it.
- One accent for the line, the open word and the phone rule. Body of the note in the soft ink, 4.5:1 or better on the page.
- Give the prose a taller line height (1.7) so the line has room to run between descenders and ascenders.
- Open the first note on load on wide screens, so the idea shows on the first screen. Nothing else moves until someone taps.
- Two notes on one line share the run until the gutter, then split. If that gets busy, move one of the words.
- Reduced motion: no draw, no fade, no glide. Notes and lines appear in their final place and every control still works.
- No hover-only content and no tooltips.

## Checks

- Real browser at 390, 800, 1024 and 1440: console clean, no sideways scroll, every button 44 px or more (the inline words included).
- Open every note at 1024 and 1440: no two notes overlap, every line ends under its own note's title, no two lines cross.
- At 390 and 800: notes open in place under their paragraph and the rail is hidden.
- Keyboard: Tab reaches each word and each open note's close button, never a closed note. Enter opens, the close button returns focus to the word, Escape closes the latest.
- Resize 1440 to 390 to 1440 with a note open: it stays open and goes back beside its word.
- With every note open, resize 1440 to 1100 to 1024: notes still never overlap and every line still ends under its own title.
- Reduced motion: the stroke is fully drawn at once and the notes are in place.
- Press G: the notes sit in columns 9 to 12 and the lines turn in column 8 and the gutter beside it.
