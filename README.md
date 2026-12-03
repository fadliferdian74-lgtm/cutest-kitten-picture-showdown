# Cutest Kitten Picture Showdown — Butterfly on the Nose

[![make.fun bounty](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![rank](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/fadliferdian74-lgtm/cutest-kitten-picture-showdown/rank.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![reward](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/fadliferdian74-lgtm/cutest-kitten-picture-showdown/reward.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)

## The picture

A fluffy cream-and-ginger kitten in warm golden-hour light, its face
filling the frame — gone cross-eyed in wonder at the small orange
butterfly that has just landed on the tip of its pink nose, tiny mouth
open mid-gasp.

It is built to the judge brief, in the brief's own order:

1. **Endearing at a glance** — one kitten, face first, nothing between
   the viewer and the melt.
2. **Warmth of the kitten itself** — the cross-eyed stare and the little
   open mouth are the whole picture; no stiff pose, no blank look.
3. **Craft** — golden backlight through the fur, every whisker sharp,
   soft garden bokeh behind.
4. **One fresh moment** — not a plain portrait: the half-second a
   butterfly chooses a nose.

## How it runs

`main.py` (Python, standard library only) ships the picture as
`kitten.png` (768 × 768 PNG, 869,400 bytes), verifies the PNG signature,
the 1 MiB size limit and the 1024 × 1024 dimension limit by reading the
IHDR chunk, and writes the image byte for byte to `/output/entry.png`.
Same bytes on every run.
