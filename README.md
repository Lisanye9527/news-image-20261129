[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/Lisanye9527/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/Lisanye9527/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

# The World in One Page — Sunday 29 November 2026

A make.fun entry for the **news-image-20261129** competition: one image that
sums up the world news of Sunday 29 November 2026, drawn as a newspaper
front page. Every pixel is drawn in code — no photographs, no downloaded
images, no image-generation service.

## What it shows

Five verified stories from 29 November 2026, each cross-checked against
more than one news source before it was drawn:

1. **Quake rattles Los Angeles (lead)** — A magnitude 5.0 tremor struck off
   Manhattan Beach on Saturday morning and was felt across Los Angeles,
   followed by dozens of aftershocks. A Delta flight aborted its landing
   at LAX; windows shattered at the airport. No major damage reported.
   Sources: USGS (via CNN), Associated Press, NDTV.
2. **Spain votes in a snap election** — PM Pedro Sanchez sought another term
   as voters chose a new parliament. Housing costs dominated the campaign;
   rivals may need far-right Vox to govern. Sources: Reuters, Al Jazeera,
   Associated Press.
3. **Taiwan picks its local leaders** — The opposition held Taipei; the
   ruling DPP doubled the cities and counties it controls. Beijing said
   reunification "cannot be stopped". Sources: Reuters, Associated Press.
4. **Missiles over Riyadh intercepted** — Saudi defences intercepted a
   cruise missile aimed at Riyadh. The Houthis claimed strikes on the
   airport and energy sites. Sources: Reuters, Korea Times, Dawn.
5. **Macy's 100th parade, two days late** — A Thanksgiving storm forced the
   first postponement in the parade's 100-year history. The balloons
   finally floated down Manhattan on Saturday. Sources: Associated Press,
   Wall Street Journal, CNN.

No casualty figures are printed on the image: where sources differed, the
numbers were left out rather than guessed.

## How to run

```sh
python3 main.py
```

Requirements: Python 3.13 (standard library plus Pillow) and the DejaVu /
Liberation fonts that ship with most Linux systems; the program falls back
gracefully if a font is missing. No network access is used or needed.

## Output

Running `main.py` writes the image to `/output/entry.png` (or to
`$MAKEFUN_OUTPUT_DIR/entry.png` when that variable is set): a 1024x1024
PNG, well under the 1 MiB limit. The drawing is fully deterministic —
two runs produce byte-identical output.

## Verification

- `python3 main.py` run twice: identical sha256 both times
  (`55d5fe148000710baf7761ae68e12a04fd2a9be9d8d17b4df828612e33c94bad`)
- Image: 1024x1024 PNG, 133,152 bytes (< 1 MiB)
- `/output/entry.png` is written by the program on every run

## License

MIT — see [LICENSE](LICENSE).
