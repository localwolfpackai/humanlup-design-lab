# DESIGN.md · HumanLup Design Lab

## The direction

Two layers.

**The pieces are loud and different.** Every piece is a made-up brand with its own palette, its own pair of Google fonts and one moment worth recording: a drag, a key, a slider. No two pieces share a palette or a face on purpose. The rule is one idea per page, real content (no lorem), and type that does the work instead of pictures.

**The frame is quiet and the same.** The showcase, the social cards and the clip outro are HumanLup's, and they stay plain so the pieces stand out: the piece's own ground and ink, its accent only on the big title, Archivo wide and heavy for the title and the number, Inter for everything else, a thin line and a checker strip. The favicon is a white line mark on `#151515`.

## Where the tokens live

There is no shared stylesheet. Each place keeps its own.

| What | Where | What is in it |
|---|---|---|
| A piece | `NNN-name/index.html`, in `:root` or the first `<style>` | That piece's colors, fonts, sizes and spacing. |
| A lab (`labs/`, from Lab 48 on) | `labs/NN-name/index.html`, the `@theme` block | Tailwind v4 tokens. A `HUMANLUP` group (frame accent `#2b44c7`) and a `BRAND` group for the made-up brand, plus a 12, 8 and 4 column grid and a G key overlay. |
| The showcase | `showcase/build.py`, the `PIECES` list | Ground, ink and title color for each piece. The build stops if ink is under 7:1 or the title is under 3:1 on the ground. |
| The showcase frame | `showcase/template.html`, the `<style>` block | `--g` ground, `--i` ink, `--a` accent (they ease between pieces), Archivo and Inter, 44 px minimum controls. |
| Social cards | `_social/card.js` | Card layout, 1080 by 1350 and 1600 by 900, Archivo, Inter and JetBrains Mono. Colors come from each job. |
| Clip outro | `_video/stage.html` | The outro, shared by every clip. Change it here once, not per clip. |
| Icons | `favicon.svg`, `favicon.ico`, `apple-touch-icon.png` at the root | The HumanLup mark. |

## Floors every piece keeps

- Body text 4.5:1 on its background, large display text 3:1. Check text that sits on a moving or changing background in every state.
- Focus is always visible, and the ring is readable on whatever it sits on (dark cards included).
- Controls at least 44 px. No sideways scroll at 360 px.
- `prefers-reduced-motion` stops loops and keeps the controls working.
