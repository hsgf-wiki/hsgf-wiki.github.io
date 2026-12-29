"""Measure the home page characters and update the list in docs/assets/cast.js. Needs Pillow and numpy.

For each picture: width divided by height, then how far the character is from the left and from the right edge in ten
rows from top to bottom, in hundredths of the height. cast.js uses the rows to leave the same space between any two characters.
"""
import re
from pathlib import Path

import numpy as np
from PIL import Image

DOCS = Path(__file__).resolve().parent.parent / "docs"
ROWS = 10


def measure(path):
    a = np.asarray(Image.open(path).convert("RGBA").getchannel("A")) > 100
    h, w = a.shape
    left, right = [], []
    for band in np.array_split(a, ROWS):
        x = np.flatnonzero(band.any(0))
        left.append(round(100 * (x[0] if len(x) else w) / h))
        right.append(round(100 * (w - 1 - x[-1] if len(x) else w) / h))
    return [round(w / h, 2), left, right]


def main():
    script = DOCS / "assets/cast.js"
    text = script.read_text()
    block = re.search(r"(?s)const CAST = \{.*?\};", text)[0]
    rows = [f'  "{n}": {measure(DOCS / f"assets/img/{n}.webp")}'.replace(", ", ",") for n in re.findall(r'"((?:golfers|caddies)/[^"]+)"', block)]
    script.write_text(text.replace(block, "const CAST = {\n" + ",\n".join(rows) + "};"))


if __name__ == "__main__":
    main()
