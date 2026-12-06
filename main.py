#!/usr/bin/env python3
"""The artwork is entry.png beside this file: a one-page newspaper front
page summing up Sunday 6 December 2026 in six stories (Pakistan mine siege
ends with 8 hostages dead; Saudi coalition strikes Houthis after a missile
aimed at Riyadh is intercepted; tunnel fire kills 26 in China; Bitcoin
slides to $43,129; Iran says it seized a U.S. vessel near Hormuz; China
fires water cannons at a Philippine ship). Standard library only, no
network, deterministic: the same bytes are written on every run. Gate:
1024x1024 pixels, at most 1 MiB.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(here, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # The gate reads exactly the bytes written: refuse a partial copy.
    if os.path.getsize(dst) != os.path.getsize(src):
        raise SystemExit("entry.png copy incomplete")


if __name__ == "__main__":
    main()
