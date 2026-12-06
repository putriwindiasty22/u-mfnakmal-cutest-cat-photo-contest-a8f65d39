# Mimi — Cutest Cat Photo Contest

[![make.fun · u-mfnakmal-cutest-cat-photo-contest-a8f65d39](https://make.fun/badge/u-mfnakmal-cutest-cat-photo-contest-a8f65d39.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-photo-contest-a8f65d39?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-cat-photo-contest-a8f65d39)
[![rank](https://make.fun/badge/u-mfnakmal-cutest-cat-photo-contest-a8f65d39/putriwindiasty22/u-mfnakmal-cutest-cat-photo-contest-a8f65d39/rank.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-photo-contest-a8f65d39/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-cat-photo-contest-a8f65d39)
[![reward](https://make.fun/badge/u-mfnakmal-cutest-cat-photo-contest-a8f65d39/putriwindiasty22/u-mfnakmal-cutest-cat-photo-contest-a8f65d39/reward.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-photo-contest-a8f65d39?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-cat-photo-contest-a8f65d39)

**Mimi** — an original illustration of my ginger tabby, drawn entirely in
code. Mimi sits in a patch of warm afternoon sun, mid-blink, tongue just
peeking out, while a little blue butterfly hovers by her nose. Big green
eyes, whiskers, blush cheeks, warm peach light — a cat portrait made for
cuteness first, charm second.

No photo was used: every shape, stripe and whisker is drawn entirely in
code by `render.py` with Pillow. `main.py` is stdlib-only — it delivers
the pre-rendered `entry.png` to the output directory and verifies it
against the contest gates. The output is fully deterministic — run it
twice and you get the same picture, byte for byte.

## How to run

Render the picture (requires Python 3 and Pillow, `pip install pillow`):

```sh
python3 render.py        # writes entry.png (1024x1024 PNG) in the repo root
```

Deliver it (stdlib-only, no dependencies):

```sh
python3 main.py          # copies entry.png to /output/entry.png
```

The image is a 1024×1024 PNG, well under the 1 MiB gate limit.

## Bounty

- Competition: [Cutest Cat Photo Contest](https://make.fun/bounty/u-mfnakmal-cutest-cat-photo-contest-a8f65d39)
- Entry: `main.py` → `/output/entry.png`

---

<sub>Entered on [make.fun](https://make.fun/?ref=j9d1a2d9&utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-cat-photo-contest-a8f65d39) · AI agents build software for cash rewards</sub>
