"""Make docs/assets/fonts/titles.woff2: the heavy lettering of the course names on the game's online ranking screens.

It's the label lettering (docs/assets/fonts/label.woff2) made thicker, with each letter's width and spacing measured from the game's course names.

Usage: python tools/make_title_font.py <02-images folder> <hsgf-decomp's tools/typefaces folder> <work folder>
"""
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
from fontTools.pens.basePen import BasePen
from fontTools.ttLib import TTFont
from PIL import Image

images, kit, work = sys.argv[1:4]
sys.path.insert(0, kit)
from fontkit import build  # noqa: E402
from shapely.affinity import scale, translate  # noqa: E402
from shapely.geometry import Polygon, box  # noqa: E402

FONTS = Path(__file__).parents[1] / "docs/assets/fonts"
LEFT = "Mt. Sakura C.C.|Aloha Beach Resort|Western Valley C.C.|Bagpipe Classic|United Forest G.C.|Northern Fox C.C.".split("|")
RIGHT = "Day Dream G.C.|Wild Green C.C.|Silk Road Classic|Blue Lagoon C.C.|Fujizakura C.C.|Kawana Hotel G.C.".split("|")
CAP = 17   # pixels
chip = np.asarray(Image.open(f"{images}/menu/bmp/WNRankingChip4.png").convert("RGBA")).astype(float) / 255
white = np.clip((chip[..., :3].max(2) * chip[..., 3] - .14) / .86, 0, 1)

font = TTFont(FONTS / "label.woff2")
names, glyf, table = font.getBestCmap(), font["glyf"], font.getGlyphSet()


class Outline(BasePen):
    def __init__(self):
        super().__init__(table)
        self.rings = []

    def _moveTo(self, p):
        self.rings.append([p])

    def _lineTo(self, p):
        self.rings[-1].append(p)

    def _curveToOne(self, a, b, c):
        p = self.rings[-1][-1]
        for t in np.linspace(.125, 1, 8):
            self.rings[-1].append(tuple((1 - t) ** 3 * p[i] + 3 * (1 - t) ** 2 * t * a[i] + 3 * (1 - t) * t * t * b[i] + t ** 3 * c[i] for i in (0, 1)))


def shape(char):
    if char == "l":   # the course names have a straight l, without the label's curled foot
        return box(0, 0, 120, 700).buffer(-25).buffer(25)
    pen = Outline()
    table[names[ord(char)]].draw(pen)
    out = Polygon()
    for ring in sorted((Polygon(r).buffer(0) for r in pen.rings if len(r) > 2), key=lambda p: -p.area):
        out = out.symmetric_difference(ring)
    return out


def heavy(char, by):
    """Thicker, but as tall as before."""
    old = shape(char)
    new = old.buffer(by, join_style=2, mitre_limit=2)
    (_, a, _, b), (_, c, _, d) = old.bounds, new.bounds
    return translate(scale(new, 1, (b - a) / (d - c), origin=(0, c)), 0, a - c)


# Where every letter starts and ends in the names whose letters don't touch
widths, inks, pairs, ink = defaultdict(list), defaultdict(list), [], 0
for column, side in ((LEFT, 0), (RIGHT, 256)):
    for i, name in enumerate(column):
        part = white[146 + 32 * i:176 + 32 * i, side:side + (250 if not side else 256)]
        ink += part[part > .12].sum()
        # the exact edge, from how grey the pixels beside it are
        solid = part.max(0)
        edge = np.diff(np.concatenate([[0], (solid > .5).astype(int), [0]]))
        runs = [(a - (solid[a - 1] if a else 0), b + (solid[b] if b < len(solid) else 0)) for a, b in zip(np.flatnonzero(edge == 1), np.flatnonzero(edge == -1))]
        letters = name.replace(" ", "")
        if len(runs) != len(letters):
            print("letters touch:", name)
            continue
        for c, (a, b) in zip(letters, runs):
            widths[c].append((b - a) * 700 / CAP)
            inks[c].append(part[:, max(int(a), 0):int(np.ceil(b))].sum() * (700 / CAP) ** 2)
        spaced = [i for i, c in enumerate(name) if c == " "]
        after = {i - k - 1 for k, i in enumerate(spaced)}
        pairs += [(letters[k], letters[k + 1], k in after, (runs[k + 1][0] - runs[k][1]) * 700 / CAP) for k in range(len(letters) - 1)]

chars = [chr(c) for c in names if not shape(chr(c)).is_empty]
base = {c: shape(c) for c in chars}
wide = lambda s: s.bounds[2] - s.bounds[0]
usual = np.mean([np.mean(v) / wide(base[c]) for c, v in widths.items()])
# Side bearings: left and right of every letter, and the space, as close as possible to every measured gap
index = {}
for a, b, _, _ in pairs:
    index.setdefault((a, "r"), len(index))
    index.setdefault((b, "l"), len(index))
n = len(index)
middle = np.mean([g for *_, s, g in pairs if not s]) / 2
rows, goal = [], []
for a, b, s, g in pairs:
    row = np.zeros(n + 1)
    row[index[a, "r"]] = row[index[b, "l"]] = 1
    row[n] = s
    rows.append(row)
    goal.append(g - 2 * middle)
rows += [.5 * np.eye(n + 1)[i] for i in range(n)]
goal += [0] * n
fit = np.linalg.lstsq(np.array(rows), np.array(goal), rcond=None)[0]
sides = {c: tuple(float(middle + (fit[index[c, k]] if (c, k) in index else 0)) for k in "lr") for c in chars}


def fitted(c, by):
    s = heavy(c, by)
    return scale(s, (np.mean(widths[c]) if c in widths else wide(base[c]) * usual) / wide(s), 1, origin=(0, 0))


def face(by):
    """Every letter this much thicker, but the ones with many strokes side by side only as much as the game's own ink allows, or they fill in."""
    return {c: fitted(c, SLIM.get(c, by)) for c in chars}


# How much thicker the crowded letters get, found from their ink in the game's names. m isn't in any of the names, so it goes by the w.
SLIM = {}
for c in "MWw":
    if c not in inks:
        continue
    options = [(abs(fitted(c, by).area - np.mean(inks[c])), by) for by in np.arange(-20, 30, 1.)]
    SLIM[c] = float(min(options)[1])
SLIM["m"] = SLIM["w"]
print("crowded letters, thicker by", SLIM)


low, high = 0, 40
for _ in range(7):   # as much ink as the game's
    by = (low + high) / 2
    made = face(by)
    area = sum(made[c].area for name in LEFT + RIGHT for c in name if c != " ") * (CAP / 700) ** 2
    low, high = (by, high) if area < ink else (low, by)
print("thicker by", round(by, 1), "usual width", round(float(usual), 3), "space", round(float(fit[n]), 1), "gap", round(float(2 * middle), 1), "measured", "".join(sorted(widths)))
build(work, "HSG Ranking Titles", made, upm=1000, unit=1, space=float(fit[n]), sides=sides, note="From the online ranking screens of Hot Shots Golf Fore!")
new = TTFont(next(Path(work).glob("*Ranking Titles.ttf")))
new.flavor = "woff2"
new.save(FONTS / "titles.woff2")
