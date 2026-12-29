"""Make the menu glove from the archive's cursor.gif: the game's own 20-second animation, at its own speed.
The thumbs-up it gives when you pick something is one long strip of frames. They come from data/thumbs-up.webp:
cursor_ok drawn at 60 frames a second with the archive's xb-tools, because the archive's GIF only has 15.

Usage: python tools/glove.py "<archive folder>"
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

OUT = Path(__file__).resolve().parent.parent / "docs/assets/img/misc"
BOX = (50, 82, 258, 330)  # holds the glove in every frame
SIZE = (146, 174)


OK_SCALE = 0.65        # the thumbs-up is drawn closer up: this makes its cuff as big as the pointing glove's
OK_MOVE = (48, 73)     # and this puts the first frame's cuff in the same place


def cut(grey):
    """The glove with a clear background and the thin dark edge it has in the game."""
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
        frames.append(cut(gif.convert("L").crop(BOX)))
        times.append(gif.info["duration"])
    frames[0].save(OUT / "glove-still.webp", quality=85, method=6)
    frames[0].save(OUT / "glove.webp", save_all=True, append_images=frames[1:], duration=times, loop=0, quality=70, method=4, minimize_size=True)
    drawn = Image.open(OUT.parents[3] / "data/thumbs-up.webp").convert("L")
    count = drawn.width // 320
    strip = Image.new("RGBA", (SIZE[0] * count, SIZE[1]))
    for i in range(count):
        frame = drawn.crop((320 * i, 0, 320 * (i + 1), drawn.height))
        small = frame.resize([round(s * OK_SCALE) for s in frame.size], Image.LANCZOS)
        page = Image.new("L", frame.size, 255)
        page.paste(small, OK_MOVE)
        strip.paste(cut(page.crop(BOX)), (SIZE[0] * i, 0))
    strip.save(OUT / "glove-thumb.webp", quality=85, method=6)
    print(len(frames), "frames", sum(times) / 1000, "seconds", (OUT / "glove.webp").stat().st_size // 1024, "KB")


if __name__ == "__main__":
    main()
