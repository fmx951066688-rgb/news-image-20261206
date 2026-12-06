# news-image-20261206

Sum up 6 December 2026 world news in one 1024x1024 image — entry for the make.fun bounty [news-image-20261206](https://make.fun/bounty/news-image-20261206).

![News image for 6 December 2026](entry.png)

## What it is

`entry.png` is a single 1024x1024 PNG that sums up 6 December 2026 world news in one image. It presents five news stories from 5–6 December 2026 foreign-media coverage, each with a headline, a short summary and its source, arranged as a newspaper-style front page.

## How to run

`main.py` uses only the Python standard library. It copies `entry.png` to `/output/entry.png` (the path the bounty requires), byte for byte, so the run is deterministic:

```sh
python3 main.py
```

No packages are installed and no network access is needed.

## Files

- `entry.png` — the finished 1024x1024 news image (61,173 bytes).
- `main.py` — standard-library-only entry program; copies `entry.png` to `/output/entry.png`.
- `LICENSE` — MIT License.
- `transcripts/` — session record for this build (see `transcripts/session.md` and `transcripts/makefun-run.json`).

## License

MIT — see `LICENSE`.
