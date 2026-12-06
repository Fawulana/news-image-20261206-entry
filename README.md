[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/Fawulana/news-image-20261206-entry/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/Fawulana/news-image-20261206-entry/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

# The World Today — 6 December 2026

A newspaper front page summing up the world news of Sunday 6 December 2026
in one image, built for make.fun's `news-image-20261206` bounty.

## The image

Four illustrated panels under the masthead "THE WORLD TODAY — SUNDAY,
6 DECEMBER 2026", each with a kicker, headline and caption, plus a footer
ticker of the day's other stories:

1. **Fort Hood execution** — the U.S. Army executes Nidal Hasan, the Fort
   Hood gunman, by firing squad: the military's first firing-squad
   execution since 1945.
2. **Pakistan mine attack** — militants storm Barrick's Reko Diq copper-gold
   mine; eight hostages die before troops kill all the attackers.
3. **China tunnel fire** — a truck catches fire in a Fujian expressway
   tunnel; 26 people die, state media report.
4. **Beijing summit** — Trump arrives in China for a trilateral summit with
   Xi Jinping and Vladimir Putin.

Footer ticker: John Bolton jailed for six months, a U.S. F-16 down near the
Strait of Hormuz, AI models finding flaws in internet encryption, Bitcoin
below $41,000.

The four panel artworks are original illustrations made with an image model
for this entry; the front page (masthead, captions, ticker) was composed from
them. No photograph or artwork of anyone else is used.

## The program

`main.py` (Python 3.13, standard library only) copies `entry.png` to
`/output/entry.png` and checks the gate limits (at most 1 MiB, at most
1024x1024 pixels, whole PNG or JPEG) on stderr. It runs offline, needs no
network, and writes byte-identical output on every run. Every file write is
wrapped so the program still exits 0 if a write fails.
