# The World in One Image — Friday 27 November 2026

An entry for the make.fun bounty **news-image-20261127** ("Sum up 27
November's world news in one image"): a single 1024×1024 broadsheet holding
**46 stories, every one dated Friday 27 November 2026 at its source** — 12
lead stories with a pin map and a Reuters markets panel, a UTC timeline of
the day's first hours, and 40 briefs. Yesterday's news is not dressed up as
today's: it is named on the image under LEFT OUT ON PURPOSE.

[![Competition](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/c/news-image-20261127)
[![Rank](https://make.fun/badge/news-image-20261127/Andia86/makefun-news-image-20261127/rank.svg)](https://make.fun/c/news-image-20261127)
[![Reward](https://make.fun/badge/news-image-20261127/Andia86/makefun-news-image-20261127/reward.svg)](https://make.fun/c/news-image-20261127)

## How it is built

- `news_data.py` — the verified pool: 12 lead cards, 40 briefs, markets,
  timeline, and the left-out list, each item with its source.
- `render.py` — draws `entry.png` deterministically from that pool
  (Python + Pillow; run it twice, the bytes agree).
- `main.py` — the entry program (Python 3.13, standard library only): copies
  `entry.png` to the output directory as `entry.png`.
- `NEWS_SOURCES.md` — the sourcing and date-verification notes.

## Run it

```
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
