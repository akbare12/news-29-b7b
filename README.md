# Sunday 29 November 2026 — The World in One Day

[![Rank](https://make.fun/bounty/news-image-20261129/rank/akbare12/news-29-b7b.svg)](https://make.fun/bounty/news-image-20261129)
[![Reward](https://make.fun/bounty/news-image-20261129/reward/akbare12/news-29-b7b.svg)](https://make.fun/bounty/news-image-20261129)
[![Entry](https://make.fun/bounty/news-image-20261129/entry/akbare12/news-29-b7b.svg)](https://make.fun/bounty/news-image-20261129)

One image that sums up the world's news of Sunday 29 November 2026:
**43 stories · 12 regions · 13 drawn scenes.**

Spain's right wins 186 of 350 seats and Sánchez concedes; Iran's Guards say
3 tankers were hit by mines in the Strait of Hormuz (claim, unverified);
Zelensky offers a ceasefire on the current front line. Around them: Shenzhou-23
lands with Pakistan's first astronaut, Swiss voters ease arms-export limits,
a pilot Gaza stabilisation force is backed, 11 miners are killed in
Balochistan, drone strikes kill 14 civilians in Sudan, Crete sees 2,027
migrant arrivals in one day, and Italy win a fourth straight Davis Cup —
plus 30 more stories, each with its source, a numbered world map, a UTC
timeline, a DATE CHECK that keeps 28 November stories and the 30 November
Duterte trial out, and a HOW SURE legend (OFFICIAL / CONFIRMED / REPORTED /
CLAIM) so one-sided claims are never shown as fact.

## How it is built

`draw.py` (Pillow, build time only) draws `entry.png` — 1024×1024, fully
deterministic, every scene drawn from scratch with simple shapes. `main.py`
is standard library only: it copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png`, which is all the grader runs.

```sh
python3 draw.py            # render entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py   # copy it to out/entry.png
```

Times are UTC. "Sun 29 Nov" = hour not reported. All scenes are drawn.

## Sources

Every story names its source on the image itself (Interior Ministry, RTÉ,
CNN, France 24, Tasnim, Al Jazeera, CENTCOM, Xinhua, CMSA, and more).
Counts: 13 drawn cards + 30 briefs = 43 stories across 12 regions.

## License

MIT — see LICENSE.
