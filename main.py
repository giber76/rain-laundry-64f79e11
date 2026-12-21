"""Entry program: write the rain-on-laundry picture to the output.

Python 3, standard library only. Deterministic: every run writes the
identical bytes of entry.png (rendered locally by render.py, which
draws the whole scene procedurally with Pillow: one smug storm cloud
raining only on the fresh laundry while the sun shines everywhere
else, the owner with her hand still on the last clothespin and the
first fat drop bursting on her forehead, the cat bone dry in the
sunbeam). Copying the finished image keeps the grader run free of
any font or library dependency.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(OUT, exist_ok=True)
shutil.copyfile(os.path.join(HERE, "entry.png"),
                os.path.join(OUT, "entry.png"))
print("wrote entry.png", file=sys.stderr)
