# Drawn to Spec — Sunday 29 November 2026 (v5, Blueprint)

[![news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/competitions/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/luckylawless1/news-image-29nov-v5/rank.svg)](https://make.fun/competitions/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/luckylawless1/news-image-29nov-v5/reward.svg)](https://make.fun/competitions/news-image-20261129)

A program that draws one image summing up the world's news of
Sunday 29 November 2026 as a single sheet of blueprint paper
(Lemo-Opuscar style: white technical line work on Prussian blue,
figures drawn in drafting order, one red rubber stamp for the
day's verdict). The sheet carries the COMPLETE UTC day: Fig. 1 a
world map with 21 numbered story balloons, Fig. 2 Spain's
election result as a dimensioned section (PP 132, PSOE 116,
Vox 52 — right bloc 184 of 350, Sánchez concedes, stamped
RESULT IN), Fig. 3 the day by the clock, and a parts list
indexing all 56 numbered stories plus 4 sport notes, ending with
the Qatar GP race result (Antonelli wins).

## Run

```sh
python3 main.py            # writes /output/entry.png (1024x1024, <=1 MiB)
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Python 3.13, standard library only (no Pillow, no network, no
clock, no unseeded randomness) — two runs write byte-identical
PNGs (106,750 bytes in the staged build; md5 in the submission
receipt).

## Design

See [DESIGN.md](DESIGN.md) for the full style contract and
layout, and [TREATMENT.md](TREATMENT.md) for the structure
choice. The story data lives in `rundown.py`; the drawing code
in `main.py`.

## The day, in one sheet

- **Lead (Fig. 2):** Spain votes — PP first on 132 seats, the
  right bloc passes the 176 majority with 184 of 350, Sánchez
  concedes and ends eight years in power.
- **Widest threads:** the Gulf blockade and Hormuz shut (8
  stories), Ukraine / Gaza / Myanmar / Kunar (11), elections
  from Taipei to Victoria (11), COP31's fossil-fuel-free text,
  two earthquakes, a record Black Friday and a $6.3bn exchange
  theft in Money, and Uganda's first mRNA Ebola trial in Health.
- **Sport:** Antonelli wins the Qatar GP; Spain beat Britain
  2-0 in the Davis Cup; Palmeiras take the Libertadores;
  Brentford beat Manchester United 4-0.
