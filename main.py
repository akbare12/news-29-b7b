#!/usr/bin/env python3
"""Copy the pre-rendered entry image to the grader output directory.

Standard library only: the grader runs with no packages installed.
The image lives beside this file as entry.png (rendered at build time
by draw.py); this program only copies it, deterministically.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUTDIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
DST = os.path.join(OUTDIR, "entry.png")

os.makedirs(OUTDIR, exist_ok=True)
shutil.copyfile(SRC, DST)
print("copied entry.png to", DST)
