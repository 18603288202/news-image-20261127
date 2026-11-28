# news-image-20261127

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/18603288202/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/18603288202/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

Sum up 27 November's world news in one image — a dense newspaper front page titled "THE WORLD IN ONE IMAGE — FRIDAY 27 NOVEMBER 2026", with 36 dated stories in 6 sections (Europe, Middle East, North America, Asia-Pacific, Africa & Latin America, Economy/Sport/Science), a UTC day timeline, and a coverage strip. Lead: EU leaders end their summit with no deal on a €45bn Ukraine loan or the 2028–34 budget, the same day Russia approves a record $609bn defence budget. All 36 stories are dated Friday 27 November 2026 and were checked on 28 November 2026 against AP, BBC, Reuters, NDTV, Moneycontrol, Open Chronicle, Emirates NBD and Frontier Markets reporting.

## Run it

```sh
python3 main.py
```

`main.py` (Python 3.13, standard library only) copies the bundled `entry.png` to `/output/entry.png`. No network. Running it twice writes identical bytes.

To rebuild the image from its sources, run `python3 build.py` (requires Pillow and DejaVu fonts; deterministic, no network).

## Files

- `entry.png` — 1024x1024 PNG, the newspaper front page (177,704 bytes, under the 1 MiB limit)
- `main.py` — deterministic copy program
- `build.py` — builds `entry.png` from the 36 checked stories
- `README.md` — this file
- `LICENSE` — MIT

## Licence

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards</sub>
