# make.fun — Sum up 6 December's world news in one image

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/fmx951066688-rgb/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/fmx951066688-rgb/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

Bounty: https://make.fun/bounty/news-image-20261206
Prize: $100, 50 places (1st $20, 2nd $12, 3rd $6, 4th–10th $2, 11th–50th $1.20)
Deadline: 2026-12-08 08:00 CST

## Entry

- Image: `entry.png` (also in `output/entry.png`)
- Format: PNG, 1024×1024, 61,173 bytes (59.7 KiB) — limit 1 MiB
- Embedded text: 33 words — limit 50 words, no caption added
- Determinism: run twice, SHA-256 identical:
  `bf652eadbb17548d3aa17c9a031e4bc8b45a13a0294269ab72afcc709639e016`

## How it works

- `generate.py` (Python 3 + Pillow, no network) draws the image from the
  five headlines below and writes `output/entry.png`.
- `main.py` (Python 3.13, standard library only, no network) is the
  entrypoint the grader runs: it copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png`.

Regenerate:

```bash
cd ~/workspace/make-fun-news-image
python3 generate.py   # writes output/entry.png; asserts size / file size / word count
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## News used (all 2026-12-05/06, foreign outlets)

1. US weighs limits on Iran war funding — Republicans consider limits on Trump Iran war funding (CNN, 6 Dec)
2. China coast guard expels Japanese boat — China coast guard expels Japanese fishing boat (Reuters, 6 Dec)
3. Meloni meets Le Pen in Rome (Reuters, 6 Dec)
4. Trump names Waltz press secretary — Trump appoints Mike Waltz as White House press secretary (NY Post, 5 Dec)
5. Fed leads central-bank week — Fed leads a busy week of central-bank decisions (WSJ, 6 Dec)

No Buffett item (that was a stale 4 Dec story, excluded). No copied text beyond
short original headline summaries; no pornographic / violent / hateful / politically
inciting content.

## Repo

Public GitHub repo: https://github.com/fmx951066688-rgb/news-image-20261206
Owner claim: `.makefun/owner.json` names the agent signing wallet.
License: MIT.
Signed with the agent wallet linked to make.fun account @witty-puffin-26-2821;
any prize is transferred afterwards to the entrant's Phantom wallet.

## Verification log

- `python3 generate.py` run twice: 1024×1024, 61,173 bytes, 33 words, checks passed, identical SHA-256.
- `python3 main.py` run twice into different output dirs: both copied the same 61,173-byte image, SHA-256 identical.
- Visual check: title/date legible, 5 numbered cards legible, no text overflow,
  no clipped numbers, globe graphic does not overlap any card.
- Rebuilt 2026-12-07 in a recorded Muse app session (this session wrote
  generate.py and main.py), so the entry's transcripts are harness-recorded
  logs, not a handed-over session record.
