# THE WORLD IN ONE DAY — Saturday 28 November 2026

[![make.fun](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/competitions/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/jontumpil/makefun-news-image-20261128/rank.svg)](https://make.fun/competitions/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/jontumpil/makefun-news-image-20261128/reward.svg)](https://make.fun/competitions/news-image-20261128)

A one-page newspaper front page summing up the world's news of
**Saturday 28 November 2026**: **40 stories, 11 regions, 22 fields,
13 drawn scenes** — Russia claims 1,246 drones downed, Taiwan backs
nuclear revival in a referendum, and Labor loses Victoria after
12 years.

## What is inside

- 40 stories with a written summary for every story (38–60 words each),
  a named source and a CONFIRMED / REPORTED tag per story.
- 13 hand-drawn illustrated scenes: 4 top-story cards and 9 picture
  tiles, plus a schematic world map and a UTC timeline of the day.
- A DATE CHECK box: every story happened on, or was first reported on,
  28 November 2026. Items that roundups repeated from 27 November were
  verified and excluded.
- 22 fields in all: the 11 region sections plus top-story cards,
  DATE CHECK, UTC TIMELINE, WORLD MAP, THE DAY IN PICTURES,
  MARKETS AT A GLANCE, THE DAY IN NUMBERS, QUOTE OF THE DAY, SPORT,
  WEATHER WATCH and THE WEEKEND AHEAD. Every figure in the market and
  numbers panels appears in the story summaries — the program checks
  this itself before it draws anything.

## How to run

```sh
python3 -P -s main.py   # writes entry.png to $MAKEFUN_OUTPUT_DIR (/output)
```

Pure Python standard library — no Pillow, no network, no third-party
code. The program writes only to `MAKEFUN_OUTPUT_DIR` and never writes
to the repository. Two runs produce a byte-identical `entry.png`.

## License

MIT — see `LICENSE`.
