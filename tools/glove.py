"""Make the menu glove from the archive's cursor.gif: the game's own 20-second animation, at its own speed.

Usage: python tools/glove.py "<archive folder>"
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

OUT = Path(__file__).resolve().parent.parent / "docs/assets/img/misc"
BOX = (50, 82, 258, 330)  # holds the glove in every frame
SIZE = (146, 174)


def cut(frame):
    """The glove with a clear background and the thin dark edge it has in the game."""
    grey = frame.convert("L").crop(BOX)
    back = Image.new("L", (grey.width + 2, grey.height + 2), 255)
    back.paste(grey, (1, 1))
    ImageDraw.floodfill(back, (0, 0), 0, thresh=2)
    solid = Image.fromarray(np.where(np.asarray(back)[1:-1, 1:-1] > 0, 255, 0).astype("uint8")).filter(ImageFilter.MinFilter(3))
    edge = solid.filter(ImageFilter.MaxFilter(7))
    shade = np.asarray(grey, float) * np.asarray(solid) / 255 + 45 * (1 - np.asarray(solid) / 255)
    a = np.asarray(edge.resize(SIZE, Image.LANCZOS))
    s = np.asarray(Image.fromarray(shade.astype("uint8")).resize(SIZE, Image.LANCZOS))
    return Image.fromarray(np.dstack([s, s, s, a]))


def main():
    gif = Image.open(Path(sys.argv[1]) / "08-animations/other/cursor/gifs/cursor.gif")
    frames, times = [], []
    for i in range(gif.n_frames):
        gif.seek(i)
        frames.append(cut(gif))
        times.append(gif.info["duration"])
    frames[0].save(OUT / "glove-still.webp", quality=85, method=6)
    frames[0].save(OUT / "glove.webp", save_all=True, append_images=frames[1:], duration=times, loop=0, quality=70, method=4, minimize_size=True)
    print(len(frames), "frames", sum(times) / 1000, "seconds", (OUT / "glove.webp").stat().st_size // 1024, "KB")


if __name__ == "__main__":
    main()
