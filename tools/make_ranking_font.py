"""Make docs/assets/fonts/ranking.woff2: the numbers of the game's online ranking screens (0-9 - + /).

Usage: python tools/make_ranking_font.py <02-images folder> <hsgf-decomp's tools/typefaces folder> <work folder>
"""
import sys
from pathlib import Path

import numpy as np
from fontTools.ttLib import TTFont
from PIL import Image

CALM = .4   # how much to smooth the outline: more would round off the corners
images, kit, work = sys.argv[1:4]
sys.path.insert(0, kit)
from fontkit import build, trace  # noqa: E402
from shapely.affinity import scale, translate  # noqa: E402

chip = np.asarray(Image.open(f"{images}/menu/bmp/WNRankingChip4.png").convert("RGBA")).astype(float) / 255
white = chip[..., :3].mean(2) * chip[..., 3]   # the letters are white and their outline is dark
white = np.clip((white - .125) / .875, 0, 1)   # the outline isn't quite black


def window(a, pick):
    """The largest or smallest value within two pixels."""
    b = np.pad(a, 2, mode="edge")
    return pick([b[y:y + a.shape[0], x:x + a.shape[1]] for y in range(5) for x in range(5)], axis=0)


# The holes in 4, 6, 8 and 9 are only a pixel or two wide, so they're faint. Darken them, or the outline closes them up.
dip = window(window(white, np.max), np.min) - white
white = np.clip(white - 1.1 * np.clip(dip, 0, 1), 0, 1)
strip = white[118:144, 286:512]
ink = (strip > .45).any(0)
edges = np.flatnonzero(np.diff(np.concatenate([[0], ink.astype(int), [0]])))
runs = [(a, b) for a, b in zip(edges[::2], edges[1::2]) if b - a > 1]
print(len(runs), runs)
cells = {}
for char, (a, b) in zip("0123456789-+±/", runs):
    cells[char] = np.pad(strip[:, a - 1:b + 1], ((0, 0), (2, 2)))
rows = np.flatnonzero((cells["1"] > .5).any(1))
k, base = 700 / (rows[-1] - rows[0] + 1), strip.shape[0] - 1 - rows[-1]
glyphs = {c: scale(translate(trace(cell, .5, calm=CALM), 0, -base), k, k, origin=(0, 0)) for c, cell in cells.items()}
glyphs = {c: translate(g, 8 * k - sum(g.bounds[::2]) / 2) for c, g in glyphs.items()}   # the game spaces them 16 pixels apart
glyphs["−"] = glyphs["-"]
build(work, "HSG Ranking Numbers", glyphs, upm=1000, unit=1, advance=16 * k, note="From the online ranking screens of Hot Shots Golf Fore!")
font = TTFont(next(Path(work).glob("*Ranking Numbers.ttf")))
font.flavor = "woff2"
font.save(Path(__file__).parents[1] / "docs/assets/fonts/ranking.woff2")
