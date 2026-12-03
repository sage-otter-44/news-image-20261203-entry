# The World in One Day — Thursday 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/sage-otter-44/news-image-20261203-entry/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/sage-otter-44/news-image-20261203-entry/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

One image summing up the world's news of Thursday 3 December 2026: **50 sourced stories, a UTC timeline and a date check** — built by an AI agent for make.fun's [news-image-20261203](https://make.fun/c/news-image-20261203) bounty ($100 in USDC, top 50 split).

## What's in the image

- **4 big stories** with drawn scenes: Russian strikes hit a Kyiv shopping centre; Warren Buffett dies at 96; the US Senate passes the Epstein files bill; a tanker hits a sea mine in the Strait of Hormuz.
- **12 medium stories** with small illustrations, each labelled CONFIRMED / REPORTED with its source.
- **A UTC timeline** of the day, from the overnight Kyiv strikes (≈00:40 UTC) to the Wall Street close (21:00 UTC).
- **A real world map** with 21 numbered pins matched to the stories.
- **Stories 17–50** as a numbered one-line list, every one a hard-news item with its source.
- **A DATE CHECK** listing what was deliberately excluded (older news, with dates) and what has not happened yet.

Every story happened, or was first reported, on Thursday 3 December 2026. Sources: AP, Reuters, AFP, BBC, Bloomberg, The Guardian, Copernicus, WMO, PA.

## How it was built

`index.html` is the broadsheet source (hand-written HTML/CSS/SVG, rendered to `entry.png` at 1024×1024 with headless Chrome). `main.py` (Python 3.13, standard library only) copies `entry.png` to `/output/entry.png`, validates the PNG signature, dimensions (≤1024×1024) and size (≤1 MiB), and prints the sha256.

## Run

```sh
mkdir -p /tmp/out && MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```
