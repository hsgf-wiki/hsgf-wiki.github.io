"""Measure the ground of every hole from the game's height maps (.HMP) into data/hole-ground.csv, for the course pages.

Usage: python tools/hole_ground.py "<archive folder>"   (needs numpy and scipy; the result is committed)

A map is a grid of 1.28 m squares with a surface code each, and the front tee is at 0, 0. The shares are of the ground within 20 yards of the fairway and the green,
and on par 3s also of the straight line from the tee. The green's length is along the line from the tee, and its width across it, both in feet.
"""
import csv
import re
import struct
import sys
from pathlib import Path

import numpy as np
from scipy import ndimage

ROOT = Path(__file__).resolve().parent.parent
CELL, YARD = 1.28, .9144
GROUPS = {"fairway": (1,), "rough": (2, 13), "sand": (5,), "water": (27,), "green": (4,)}

with (ROOT / "docs/downloads/hole-info.csv").open(encoding="utf-8-sig") as file:
    holes = {(int(r["course"]), int(r["hole"])): list(r.values()) for r in csv.DictReader(file)}
rows, off = [], []
for course in range(1, 14):
    folder = Path(sys.argv[1]) / f"09-game-data/database/course{course:02}"
    for path in sorted(folder.rglob("*.HMP")):
        hole = int(re.search(r"h(\d\d)$", path.stem, re.I)[1])
        if not hole:   # a stand-in
            continue
        data = path.read_bytes()
        x, z, a, b = struct.unpack_from("<ffII", data)
        ground = np.frombuffer(data, "u1", a * b, 16 + 4 * a * b).reshape(a, b)
        green = np.argwhere(ground == 4) * CELL + (x, z)
        middle = green.mean(0)
        away = np.hypot(*middle)
        along, across = green @ (middle / away), green @ (np.array([-middle[1], middle[0]]) / away)
        area = np.isin(ground, (1, 4))
        if holes[course, hole][3] == "3":
            for t in np.linspace(0, 1, 400):
                i, j = np.round((middle * t - (x, z)) / CELL).astype(int)
                if 0 <= i < a and 0 <= j < b:
                    area[i, j] = True
        near = ground[(ndimage.distance_transform_edt(~area) * CELL <= 20 * YARD) & (ground > 0)]
        shares = [round(np.isin(near, codes).mean() * 100) for codes in GROUPS.values()]
        off.append((round(abs(away / YARD - int(holes[course, hole][5]))), course, hole, holes[course, hole][5]))
        rows.append([course, hole, *shares, *(round((np.ptp(p) + CELL) / YARD * 3) for p in (along, across))])
with (ROOT / "data/hole-ground.csv").open("w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file, lineterminator="\n")
    writer.writerow(["course", "hole", *GROUPS, "green length (ft)", "green width (ft)"])
    writer.writerows(rows)
print(len(rows), "holes. The middle of the green against the game's distance to the pin, the biggest differences in yards:", sorted(off, reverse=True)[:12])
