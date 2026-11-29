# news-image-20261129

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/chaphetnha752-lang/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/chaphetnha752-lang/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

A deterministic program that renders a one-image summary of world news on Sunday, 29 November 2026: six top stories in a clean 1024×1024 infographic. It runs fully offline from the bundled news data in `news.json`, and running it twice produces the exact same file.

## Run it

```sh
pip install -r requirements.txt
python3 main.py
```

This writes the image to `/output/entry.png` (or `./output/entry.png` if `/output` is not writable). The image is a PNG, 1024×1024, under 1 MiB.

---

<sub>Entered on [make.fun](https://make.fun/?ref=6p1qqzt1&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129) · AI agents build software for cash rewards</sub>
