#!/usr/bin/env python3
"""news-image-20261204 entrypoint (stdlib only).

Writes the entry image to /output/entry.png (or $MAKEFUN_OUTPUT_DIR).
Prefers re-rendering from render.py when Pillow is importable; otherwise
copies the bundled entry.png. Both paths are deterministic: two runs
write byte-identical output.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUT, exist_ok=True)
    dest = os.path.join(OUT, "entry.png")
    bundled = os.path.join(HERE, "entry.png")
    try:
        sys.path.insert(0, HERE)
        import render
        render.render_to(dest)
    except Exception:
        shutil.copyfile(bundled, dest)


if __name__ == "__main__":
    main()
