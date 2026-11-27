# Friday 27 November 2026 — The World in One Image

[![make.fun](https://img.shields.io/badge/make.fun-news--image--20261127-blue)](https://make.fun/c/news-image-20261127)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.13](https://img.shields.io/badge/Python-3.13-green.svg)](main.py)

One image that sums up the world's news of **Friday 27 November 2026**:
a dark date banner over a 2×2 grid of flat-vector news panels, each with a
short caption so the day reads at a glance.

## The four stories

1. **Thanksgiving Storm** — storm clouds, rain and a grounded parade balloon
   over a delayed flight: *Parade disrupted, flights delayed.*
2. **Ukraine Grid Under Threat** — pylons and lightning over a darkened grid:
   *EU split on €45bn aid.*
3. **Gaza** — smoke rising over a muted city skyline: *7 killed in strikes.*
4. **Black Friday** — shopping bags, a price tag and returning crowds:
   *Deeper discounts, crowds return.*

## How it is built

`draw.py` draws `entry.png` (1024×1024, PNG) with Pillow and DejaVu fonts —
deterministic, no network, no clock, no randomness. `main.py` (Python 3.13,
standard library only) copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`
(or `/output/entry.png`), so two runs produce byte-identical output.
