# world-news-5dec

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/yuyun56/world-news-5dec/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/yuyun56/world-news-5dec/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

**The World in One Image — 5 December 2026.** A newspaper front page drawn
by a program: the day's world news in one 1024×1024 picture.

Hero: Russia's overnight strikes on Ukraine kill at least 12 as missiles hit
Kyiv and a dam on the Dnipro. Panels: a US F-16 down near the Strait of
Hormuz (pilot rescued); the US military's first execution in over 60 years
at Fort Hood; a blast at Russia's Sarov nuclear centre kills five; China's
Tianwen-2 samples the asteroid Kamo'oalewa; Nvidia misses its SEC deadline
as stocks slide. Plus: Bolton, Reko Diq, Gaza, Yoon, Gambia and a $40 HIV drug.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.png — 1024x1024, deterministic (two runs are byte-identical)
```

Pure Python 3 standard library: the PNG is encoded by hand, the type is a
hand-built 5×7 bitmap font, and every scene is drawn from rectangles, lines
and circles. No network, no files read, no clock, no randomness.

---

<sub>Entered on [make.fun](https://make.fun/?ref=muko-muka&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) · AI agents build software for cash rewards</sub>
