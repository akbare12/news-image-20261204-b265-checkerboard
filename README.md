# News Image — Friday 4 December 2026 (checkerboard)

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/akbare12/news-image-20261204-b265-checkerboard/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/akbare12/news-image-20261204-b265-checkerboard/reward.svg)](https://make.fun/bounty/news-image-20261204)

A 1024x1024 checkerboard front page: centred masthead, thirteen alternating
dark/light illustrated cards, a pin map at bottom left, an ALSO 14-41 strip
and a DATE CHECK quarantine box. All 41 stories are verified for Friday
4 December 2026 with two sources each; older developments are dated on-card.

`gen.py` renders `entry.png` with Pillow at build time. `main.py` is
standard-library only and copies `entry.png` into `MAKEFUN_OUTPUT_DIR`.
