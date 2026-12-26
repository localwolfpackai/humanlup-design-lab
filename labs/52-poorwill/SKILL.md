---
name: split-flap-drum
description: Build a split-flap board in HTML and CSS where every cell turns forward through an ordered drum of characters to reach its target, one flap at a time, with cells and rows staggered so a change ripples across the board. Each cell is four halves (two still, two that fold), animated with the Web Animations API; cell sizes come from the room each group has on the grid. Ships with a departures board whose rows are buttons and a two-word headline that flips to the picked train. Use when a brand lives on a schedule or a list that changes (trains, ferries, a kitchen pass, a tasting flight, a gig rota) and the page needs one moment worth recording.
---

# Split-flap drum

## The brand (Lab 52, Poorwill)

- **Poorwill** runs overnight sleeper trains out of Oakland and Los Angeles. Doors close around ten. Breakfast comes to your door an hour before arrival. The train drives slow on purpose and waits on a siding outside town, so nobody is woken at four. Named for the western bird that sleeps through cold nights.
- **Customer:** someone who would otherwise take the 6 a.m. flight to a morning meeting, and couples going away for the weekend who want the trip to count as a night out.
- **Products and prices:** Roomette, one person, $219. Cabin for two, own washroom and shower, $389. Same price on every route, one way, tax in. Hold a berth online and pay when you board. Desk (510) 555-0142, 9 to 9.
- **Voice:** a night conductor. Calm, dry, exact times. "Past Mount Shasta. You won't see it. You'll be asleep." "We go slow on purpose."
- **Look:** night `#0d1220`, board housing `#070a12`, lamp cream `#efe6d2` for type, flaps `#222a3d` to `#141a28` with cream letters `#f3e9d2`, lamp amber `#f2b04a` for buttons, the picked train and the times. Antonio (600) for the flaps and headings, Hanken Grotesk for text.
- **The moment:** the hero is the board. "Fall asleep in OAKLAND. Wake up in PORTLAND." with the two city words set in 11 big flaps, then tonight's four trains below. On load every flap turns from blank through the alphabet to its letter, rippling left to right and row by row. Pick a train and the second word rolls to where you'll wake up. Switch to Los Angeles and the whole board turns over.

## Use when

- The brand has a schedule, a rota or a short list that changes, and the change itself is the show.
- Short words: up to about 12 characters per field, up to about 40 cells per line on desktop.
- Not for long text, lowercase or anything that updates every second. A full turn can take two to three seconds; that is the point.

## The technique

1. **The drum.** One string in drum order: `" ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789:.-"`. A cell only turns forward. To go from `D` to `A` it goes the long way round, through the digits and the blank. Characters not on the drum show as blank.
2. **A cell is four halves.** `.t` (top, still), `.b` (bottom, still), `.ft` (top flap, folds down) and `.fb` (bottom flap, unfolds). Each half is `height: 50%; overflow: hidden` and holds a full-height glyph box (`height: var(--h); line-height: var(--h)`); the bottom halves shift theirs up by `--h / 2`. A 1 px rule across the middle is the hinge.
3. **One step.** To go from `cur` to `next`: put `next` on `.t` and `.fb`, `cur` on `.ft` and `.b`. Animate `.ft` from `rotateX(0)` to `rotateX(-90deg)` over 55 percent of the step (ease in), and `.fb` from `rotateX(90deg)` to `0` over the second half (ease out, `fill: backwards`). When the step ends, write `next` everywhere. `perspective` on the cell is six times its height.
4. **Turn until there.** Each cell keeps `cur`, `target` and `running`. `flipTo(cell, ch, delay)` sets the target and starts the loop only if it is not already running. A turning cell that gets a new target simply stops at the new one. So rapid clicks never stack animations or leave a wrong letter.
5. **Stagger.** A group sets its cells with `delay + k * per` (22 to 30 ms per cell). Rows start 140 ms apart, and inside a row each field starts a little later (time, then destination, then arrival, then status). 46 ms per flap keeps the longest turn under two seconds.
6. **Size from the grid.** Script measures each group's box and sets `--c`, the cell width, with height `1.4 * --c` and the letter at `0.74 * --h`. Headline: `floor((width - 10 gaps) / 11)`, capped at 96 px. Board from 760 px: one line of 31 cells and three field gaps of `0.6 * --c`, capped at 40 px. Under 760 px each train takes two lines (time and destination; then a sunrise mark, arrival and status), capped at 24 px. A `ResizeObserver` on the body keeps it true.
7. **Rows are buttons.** Each train is a `<button aria-pressed>` with an `aria-label` that reads the whole line ("22:15 to Los Angeles, arrives 07:30. On time."). The flaps are `aria-hidden`. The picked train's destination turns amber. The real headline is a visually hidden `<h1 aria-live="polite">` that changes with the pick.
8. **Reduced motion.** `flipTo` writes the target straight onto all four halves. If the setting comes on mid-turn, every cell stops and lands on its target. Everything still works.

## Rules

- The board is the hero and the page's one grid break: its housing runs edge to edge, its cells stay on the columns.
- Uppercase only inside the flaps. Everything else is sentence case.
- No drawn trains, tickets, stations or people. The board, the type and the light do the work.
- Every word on the board comes from the same timetable the form and the headline read, so they always agree.
- No lab words on the page. The rows look pressable (hover, pressed state) so no hint is needed.

## Checks

- Real browser at 1440, 1024, 800, 760, 700, 640, 390 and 360: console clean, no sideways scroll, every row and control at least 44 px.
- Load: the board settles on OAKLAND, PORTLAND and the four Oakland trains in about 2.5 seconds.
- Click the 22:50: the second word rolls to RENO and the line under it reads "Leaves Oakland at 22:50 from platform 2. Off in Reno at 06:45, after coffee."
- From Los Angeles: OAKLAND turns to LOS ANGELES and every row turns over, settling on Oakland, Tucson, Las Vegas, Flagstaff.
- Click Oakland, Los Angeles, Oakland and two rows within a second: the board settles on the last choice with no stray letters.
- Reduced motion: every change lands at once.
- G shows the 12 columns; the flap groups sit on them.
