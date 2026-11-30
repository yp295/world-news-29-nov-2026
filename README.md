# The World in a Day — Sunday 29 November 2026

[![Competition](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![Rank](https://make.fun/badge/news-image-20261129/yp295/world-news-29-nov-2026/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![Reward](https://make.fun/badge/news-image-20261129/yp295/world-news-29-nov-2026/reward.svg)](https://make.fun/bounty/news-image-20261129)

Entry for the [make.fun bounty "Sum up 29 November's world news in one image"](https://make.fun/bounty/news-image-20261129) (competition `news-image-20261129`).

One image sums up the world's news of **Sunday 29 November 2026** — 43
stories, all verified as events of that day in some time zone.

![The world in a day — 29 November 2026](news.png)

## The day's lead story

**Spain votes — PP wins, Vox kingmaker.** In Sunday's general
election the conservative People's Party won 132 of 350 seats, the
Socialists 116, and Vox 52 — so PP + Vox hold 184 seats, above the
176 majority, and the far right enters national government for the
first time since 1975. Turnout was 79.52%, the highest since 1982.
Sánchez conceded defeat on Sunday night.

The lead takes the top half of the page: a 350-seat hemicycle of
Congress drawn dot by dot, the headline, and the key numbers. The
layout follows the weight of the news instead of a fixed grid — that
is the point of this entry.

## The 13 stories

| # | Story | Source | Label |
|---|-------|--------|-------|
| 1 | Spain votes — PP wins, Vox kingmaker (PP 132, PSOE 116, Vox 52; PP+Vox 184) | Reuters · AP · Le Monde | CONFIRMED |
| 2 | Eisenkot ends unity talks with Netanyahu | CNN | CONFIRMED |
| 3 | Iran rial crosses 3 million per dollar, first time ever | Al Jazeera | CONFIRMED |
| 4 | OPEC+ holds Q1 2027 output; 2027 quotas deferred to June | Reuters | CONFIRMED |
| 5 | Swiss referendums: arms exports eased 54.29%, noisy fireworks banned 59.76% | FSO | OFFICIAL |
| 6 | Qatar GP — Antonelli wins, Mercedes 1–2 | Reuters | CONFIRMED |
| 7 | Márquez farewell in Valencia — Fernandez wins, Márquez 2nd in his last race | Reuters | CONFIRMED |
| 8 | [UPDATE] Tirana day 2 — >60 hurt Saturday + 12 Sunday | Reuters | CONFIRMED |
| 9 | Bangladesh clashes — 2 dead in Shariatpur and Gopalganj | AFP | CONFIRMED |
| 10 | Balochistan miners — 11 killed in Kohlu | Reuters | CONFIRMED |
| 11 | Sudan drones — 14 civilians killed in West Kordofan | AFP | REPORTED |
| 12 | West Bank first death penalty — military to seek it under the amended law | Reuters | CONFIRMED |
| 13 | [CLAIM] Sirik fishing boat — Iran claims a US drone hit it; owner missing | Tasnim / AFP | CLAIM |

Plus **ALSO 14–37** (Crete migrants, China on Taiwan, the Incheon
boat collision, the Nations Championship final France 40–34 South
Africa, England's T20 series win, Feeney's Supercars title, the Gaza
force pilot, Netanyahu rejecting the 15-point plan, and more) and
**MORE VERIFIED 38–43** (Darwin's worm stone, Fiji's Dubai Sevens win,
SpaceX denying the Starlink-Iran report, and more).

## The day in numbers

- **3,000,000** — rials per US dollar in Iran, first time ever
- **1,017** — drones Russia claims to have downed overnight, second night above 1,000
- **40–34** — France beat South Africa in the Nations Championship final
- **54.29%** — Swiss yes vote to easing arms exports
- **31.476s** — Antonelli's Qatar GP winning margin
- **79.52%** — turnout in Spain, highest since 1982

Region count: Europe 15 · Asia 10 · Middle East 8 · Oceania 7 · Africa 1 · Global 2.

## Date check — what we left out

Stories that look like 29 November but are not: the Kyiv media
decree (signed Saturday 28 Nov), the Surif arson (Saturday night),
the Pakistan troops ceremony (Saturday), the Washington Post Starlink
report (Saturday — only SpaceX's denial is Sunday), Mike Love's death
(Saturday), Manchester United 0–4 Brentford (Saturday). Not yet:
the Duterte ICC hearing (Monday) and Spain's overseas votes (4–7 Dec).

## How it was made

The image is vector-only — no photos — drawn in code with Pillow
from the verified research in `SOURCES.md` (kept in the working
folder, not this repository). The layout is lead-dominant: one story
takes half the page, the rest fit the space their weight earns.

## Run it

`main.py` is Python 3.13, standard library only, no network. It
copies `news.png` byte-for-byte to the output image and verifies the
copy with SHA-256:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.png — identical bytes to news.png
```

## Verify it

```sh
# image limits: 1024x1024, under 1 MiB
python3 -c "from PIL import Image; im = Image.open('news.png'); print(im.size, im.format)"
ls -l news.png

# determinism: two runs must write identical bytes
mkdir -p out1 out2
MAKEFUN_OUTPUT_DIR=out1 python3 main.py
MAKEFUN_OUTPUT_DIR=out2 python3 main.py
sha256sum out1/entry.png out2/entry.png news.png
```

## License

MIT — see [LICENSE](LICENSE).
