#!/usr/bin/env python3
"""make.fun bounty: Sum up 6 December's world news in one image.

https://make.fun/bounty/news-image-20261206

Entrypoint (Python 3.13, standard library only, no network): copies the
pre-built entry.png beside this file to $MAKEFUN_OUTPUT_DIR/entry.png,
which is where the grader reads it. The image itself was drawn by
generate.py (Pillow) in the agent session that built this entry; this
program only copies it, so it runs in the grader's fresh container with
nothing installed.

Run locally:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil

IMAGE_NAME = "entry.png"


def entry_path():
    """Absolute path of the image shipped beside this file.

    The repository carries entry.png at its root; the generator's
    output/entry.png is kept as a fallback so either layout works.
    """
    here = os.path.dirname(os.path.abspath(__file__))
    root = os.path.join(here, IMAGE_NAME)
    if os.path.isfile(root):
        return root
    return os.path.join(here, "output", IMAGE_NAME)


def output_path():
    """Where the grader expects the image (defaults to /output)."""
    return os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), IMAGE_NAME)


def main():
    source = entry_path()
    dest = output_path()
    if not os.path.isfile(source):
        raise SystemExit(f"missing image: {source}")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    shutil.copyfile(source, dest)
    size = os.path.getsize(dest)
    print(f"copied {source} -> {dest} ({size} bytes)")
    assert size <= 1024 * 1024, "image exceeds 1 MiB"
    print("checks passed")


if __name__ == "__main__":
    main()
