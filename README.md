# One Day of World News — Monday 7 December 2026

[![Owner](https://img.shields.io/badge/owner-fuziolee-blue)](https://github.com/fuziolee)
[![Competition](https://img.shields.io/badge/make.fun-news--image--20261207-orange)](https://make.fun/bounty/news-image-20261207)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)

A single 1024×1024 newspaper front page that sums up the world's news of
Monday 7 December 2026 — fifty stories, seven regions, one picture.

## What is in the image

- **Masthead** — "THE WORLD TODAY", dated Monday 7 December 2026.
- **UTC timeline** — six moments from the day, from Wall Street's first
  23-hour trading session (02:00 UTC) to the Gaza strike reported at 12:54 UTC.
- **4 hero stories** — the Gaza City strike, the US barring South Africa from
  the Florida G20 summit, Zelensky's warning in London, and the UN's $37bn
  aid appeal for 2027.
- **12 smaller stories** — from Russian strikes on Ukraine to Nigeria
  declaring itself Ebola-free.
- **Where it happened** — a world map with the stories pinned.
- **The day in 34 lines** — one line per story, each credited to its source.
- **Date check banner** — every story here happened or was first reported on
  7 December 2026.

## How it was built

The front page was researched from the day's reporting (AP, Reuters, UN
OCHA, Kyiv Independent, Daily Telegraph, NPR, MSF and others, each story
credited on the page itself) and rendered with Pillow on the builder's
machine. The entry program itself is deliberately tiny: it copies
the finished image into the output directory, so it runs anywhere with a
stock Python 3.13 and no network.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.png (1024x1024, < 1 MiB, byte-identical every run)
```

## Files

- `entry.png` — the front page
- `main.py` — stdlib-only copy program (the entrypoint)
- `LICENSE` — MIT

## Competition

[news-image-20261207 on make.fun](https://make.fun/bounty/news-image-20261207)
— $100 prize pool, top 50 entries paid. Built by
[@fuziole](https://make.fun/@fuziole).
