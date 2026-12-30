"""Draw the two 88x31 buttons: the link button for other sites, and the footer's "Best viewed on" badge.

Usage: python tools/make_badges.py "<folder with the HSG typefaces>"   (needs Pillow; the results are committed)
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

FONTS = Path(sys.argv[1])
OUT = Path(__file__).resolve().parent.parent / "docs/assets"
W, H, BIG = 88, 31, 8


def button(top, bottom):
    """A bevelled plate, drawn large and made smaller so the edges are smooth"""
    image = Image.new("RGBA", (W, H))
    draw = ImageDraw.Draw(image)
    for y in range(H):
        draw.line((0, y, W, y), fill=tuple(round(a + (b - a) * y / H) for a, b in zip(top, bottom)) + (255,))
    draw.line((0, 0, W, 0), fill=(255, 255, 255, 255)); draw.line((0, 0, 0, H), fill=(255, 255, 255, 255))
    draw.line((0, H - 1, W, H - 1), fill=(20, 20, 30, 255)); draw.line((W - 1, 0, W - 1, H), fill=(20, 20, 30, 255))
    return image


def write(image, text, font, size, middle, y, fill, edge=1.2):
    layer = Image.new("RGBA", (W * BIG, H * BIG))
    ImageDraw.Draw(layer).text((middle * BIG, y * BIG), text, font=ImageFont.truetype(str(FONTS / font), size * BIG), fill=fill, anchor="mm", stroke_width=round(edge * BIG), stroke_fill="#24242c")
    image.alpha_composite(layer.resize((W, H), Image.LANCZOS))


link = button((47, 143, 91), (11, 61, 36))
face = Image.open(OUT / "icon.png").convert("RGBA").resize((27, 27), Image.LANCZOS)
link.alpha_composite(face, (2, 2))
write(link, "Hot Shots", "HSG Signpost.ttf", 10, 58, 8, "#ffffff")
write(link, "Golf Fore!", "HSG Signpost.ttf", 10, 58, 17, "#ffffff")
write(link, "WIKI", "HSG Signpost.ttf", 8, 58, 25.5, "#ffd23d")
link.save(OUT / "img/misc/hsgf-wiki-88x31.png", optimize=True)

best = button((66, 78, 150), (20, 26, 62))
write(best, "Best viewed on a", "HSG Label Text.ttf", 9, 44, 9, "#dfe4f2", .8)
write(best, "PlayStation 2", "HSG Label Text.ttf", 12, 44, 21, "#6cc3ff", 1)
best.save(OUT / "img/misc/best-viewed-88x31.png", optimize=True)
