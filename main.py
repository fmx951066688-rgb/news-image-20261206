"""News image 2026-12-06 — entry program.

Copies the finished 1024x1024 image (entry.png, in this repository)
to /output/entry.png. Standard library only, no network, deterministic:
the output bytes are exactly the bytes of entry.png.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
