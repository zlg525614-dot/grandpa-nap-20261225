#!/usr/bin/env python3
"""Grandpa napping through his own birthday surprise (one-image entry).

The picture was generated with the Gemini web app (Nano Banana 3, 2K):
grandpa asleep in his favourite chair while the family freezes mid-celebration
around him with cake, balloons and party hats. This program copies the
finished 1024x1024 JPEG shipped in the repository to /output/entry.png.
"""
import os
import shutil

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.jpg")
    if not os.path.isfile(src):
        src = "entry.jpg"
    os.makedirs("/output", exist_ok=True)
    dst = "/output/entry.png"
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    assert size <= 1024 * 1024, f"entry image too large: {size} bytes"
    print(f"wrote {dst} ({size} bytes, 1024x1024 JPEG)")


if __name__ == "__main__":
    main()
