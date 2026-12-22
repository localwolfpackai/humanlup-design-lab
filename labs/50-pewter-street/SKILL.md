---
name: pour-stream
description: Pour a liquid down the page on a 2D canvas, timed to a real process. Each slice leaves the spout with the color and width of its moment, falls under gravity and thins as it speeds up, so the color history travels down the stream; what lands fills an edge-to-edge band to the amount poured, its color the running average of what landed. Ships with an espresso shot model (pre-infusion drips, a steady rope, blonding, stop at weight) and one-change advice. Use when a brand sells something poured or timed (espresso, honey, beer, paint, resin, sand) and the page needs one moment worth recording.
---

# Pour stream

## The brand (Lab 50, Pewter Street)

- **Pewter Street** roasts espresso in Worcester, Massachusetts. Every bag ships with its recipe and a grind to start from. Reply to the bag's email or text the roastery with how a shot tasted and a person writes back with the one thing to change.
- **Customer:** someone a month into a home espresso machine who throws away the first half of every new bag.
- **Products and prices:** Harbor Blend, 12 oz, $21. Kibira (washed, Burundi), 12 oz, $24. Every two weeks, $18 a bag.
- **Voice:** a patient barista at the counter. Short sentences, real numbers, one change at a time ("One step finer. Change nothing else."). Never more than one instruction per reply.
- **Look:** crema paper `#efe5d6`, dark roast ink `#21150e`, copper `#9c4a1c` for focus and the reply rule. Young Serif for display (one weight, set at 400), Figtree for text and numbers. The only color that moves is the shot.
- **The moment:** "Your third shot is the good one." sits left; the counter card sits right. A second after load the first shot of a fresh bag pours down the gutter between them: beads during pre-infusion, then a dark rope that turns hazel and blonde, landing in a band of crema that runs edge to edge across the foot of the hero. The card counts seconds and grams and stops at 36 g: "Sour, 21 seconds. Go one step finer." Grind 10 is sour at 24.5 s; grind 9 lands at 28 s, "That's the one." The third shot is the good one.

## Use when

- The product is poured, dripped or timed, and how it pours says whether it went right.
- You want a before and after that ties to a number on screen (seconds, grams, ml) and to a verdict.
- Not for splashes, fluids that fill shapes, or anything that needs real fluid simulation. One stream per page.

## The technique

1. **A process curve.** Map normalized time `u` (0 to 1) to flow `f(u)`: near zero during pre-infusion (`u < 0.1`), a smoothstep up to full by `0.28`, then thinning by 38 percent over the second half. Precompute the integral of `f` so grams follow `out * f * dt / (∫f * D)` and the pour stops at exactly the target weight.
2. **Shot time from one dial.** `T = 28 + (9 - grind) * 3.5` seconds, with the dial held to 3 to 14 (49 s at the fine end, 10.5 s at the coarse end) so the time never reaches zero. The visual duration is `D = 1.1 + 0.2 T`, so a slow shot also looks slow. The counter shows `u * T`, the real seconds.
3. **Color from the same clock.** Five stops from ristretto `#1e0e07` through hazel to blonde `#cc9e62`. A skew `k = clamp((28 - T) / 7, -1, 1)` moves the curve: fast shots (`k > 0`) blonde early and pour wider; slow shots (`k < 0`) stay dark and thin. Multiply each slice by `1 + 0.42 (noise(i * 0.19) - 0.5) + 0.16 (noise(i * 1.3) - 0.5)` for the striping.
4. **Emit slices.** Every frame push `{y: -8, v: 90, color, width, on, mass}` at the spout. While `f < 0.12`, emit only every ninth frame and mark it `on: false`: those draw as beads, not rope.
5. **Fall and thin.** `v += 2200 dt; y += v dt`. Half-width is `w * (90 / v)^0.25 * 0.62`, so the rope is widest at the spout and narrows as it speeds up.
6. **Draw runs, not slices.** Consecutive `on` slices form one path (left edge down, right edge up) filled with a vertical gradient that takes a stop from each slice's own color (at most 160 stops). Per-slice quads show seams; one path does not. Overlay the same path with a horizontal gradient (light at 22 percent, clear at 50, shadow at the right edge) so it reads round. Extend the oldest slice to the surface so the rope always meets the cup.
7. **Land.** Any slice below the surface leaves the list, adds its mass to the pool and mass-weights its color into the pool's average. The pool is an edge-to-edge band whose height is `floor * 0.9 * grams / out`, filled top to bottom crema to liquid to 70 percent liquid, with a crema color by shot type (pale for sour, hazel for right, dark for bitter) and a fixed mottle of small ellipses so it does not crawl. A ripple near the stream decays by `0.12^dt`.
8. **Stop at rest.** When the last slice lands and the ripple is under 0.01, the loop ends. Before the next shot, drain the band over 0.4 s.
9. **Find the spout on the grid.** A hidden grid item (`#spout`, columns 7 and 8 on desktop, 6 to 8 on tablet, 4 on phones) gives the stream's x; a `#floor` item gives the surface. The pour lives in the gutter between the words and the card, so it never crosses text. If the x would cross a nav link (tablets, phones), clip the stream under the nav and feather the cut over 56 px.

## Rules

- No drawn machine, portafilter, cup or hands. The stream and the band are the only actors.
- The band is the page's single grid break. Everything else stays on the grid.
- Numbers on the card come from the same model that draws the pour. The advice is one change, in the brand's voice.
- Reduced motion: no pour. The band fills at once in the shot's color and the verdict lands. The dial and pull still work.
- Announce the verdict once in a polite live region; the live counters are `aria-hidden`.
- No lab words on the page. The brand gives the hint ("Set grind to 10").

## Checks

- Real browser at 390, 800 and 1440: console clean, no sideways scroll at 360, every control 44 px or more.
- Load: the first shot pours at grind 11 and lands "Sour, 21 seconds." Set grind to 10, pull: "Sour, 24.5 seconds." Set grind to 9, pull: "That's the one." with 28 s. Two finer than that: "Bitter, 35 seconds." The dial stops at 3 (49 s) and 14 (10.5 s).
- Stream x sits in the gutter between columns 7 and 8 at 1440 (press G mid-pour).
- At 800 and 390 the stream starts under the nav, not across "How it works" or "Bag".
- Reduced motion: the verdict lands with no pour and the next pull still works.
