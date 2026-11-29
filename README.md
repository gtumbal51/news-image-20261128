# Saturday Ledger

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/gtumbal51/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/gtumbal51/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

**Saturday Ledger** — the world on one page, Saturday 28 November 2026.
A dense broadsheet of **38 real stories** from that day: 4 illustrated
leads, 10 illustrated panels, 24 one-line briefs, a six-figure day in
numbers, a world map with numbered pins, and a date check.

## The day's headlines

- **Kunar school blast** — an explosion at a mining-explosives depot
  beside a school in Asadabad killed 10 people, most of them children.
- **Taiwan votes** — the KMT holds Taipei (Chiang Wan-an 53.7%) while the
  DPP doubles its local seats.
- **Victoria landslide** — the Coalition ends 12 years of Labor rule;
  Jess Wilson becomes the first woman elected premier.
- **Myanmar wedding strike** — an airstrike on a wedding venue in Moe Bye
  kills 21, including five children.

## How it is built

The image is pre-rendered as `entry.png` (1024×1024, Pillow + Liberation
fonts) by `draw_saturday.py`. The entry program `main.py` is stdlib-only:
it copies `entry.png` to `$MAKEFUN_OUTPUT_DIR` and verifies the PNG
(signature, IHDR/IEND, per-chunk CRC, 1024×1024 dimensions). No system
font or third-party package is needed at run time.

Story research and sources are listed in `stories-20261128.md`.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
# -> out/entry.png
```
