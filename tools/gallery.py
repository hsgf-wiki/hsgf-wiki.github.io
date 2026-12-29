"""The Box Art page's gallery: framed pictures with the source under each one.

sync_archive.py calls apply(). Run this file with the archive's folder to remake the pictures (needs Pillow).
"""
import html
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs/assets/img/box-art"
SIZES = ROOT / "data/box-art-sizes.json"
PAGE = "history/box-art.md"
PSX = "https://psxdatacenter.com/psx2/images2/"
ORG = "https://archive.org/details/"
PRESS = ORG + "sony_press_materials_disc_2005"
C, W, P = "covers/", "official art/wallpapers/4_", "official art/character art/"

# Heading the gallery goes under (or a new heading, and the one it goes before) -> [(name, file in the archive, title, details, source)]
GALLERIES = [
    ("## THE COVERS", None, [
        ("usa", C + "USA SCUS-97401 - full wrap.jpg", "North America", "SCUS-97401, full cover, 2004", ORG + "hot-shots-golf-fore-ps2-hiresscans"),
        ("usa-greatest-hits", C + "USA Greatest Hits SCUS-97515 - front (small).jpg", "Greatest Hits", "SCUS-97515, front",
         "https://www.pricecharting.com/game/playstation-2/hot-shots-golf-fore-greatest-hits"),
        ("japan-front", C + "Japan SCPS-15059 - front.jpg", "Japan", "SCPS-15059, front, 2003", PSX + "hires/SCPS-15059/SCPS-15059-F-ALL.html"),
        ("japan-back", C + "Japan SCPS-15059 - back.jpg", "Japan", "SCPS-15059, back, 2003", PSX + "hires/SCPS-15059/SCPS-15059-B-ALL.html"),
        ("japan-best", C + "Japan the Best SCPS-19301 - front.jpg", "Japan, the Best", "SCPS-19301, front, 2004", PSX + "hires/SCPS-19301/SCPS-19301-F-ALL.html"),
        ("japan-best-reissue", C + "Japan the Best SCPS-19319 - full wrap.jpg", "Japan, the Best Reissue", "SCPS-19319, full cover, 2005", ORG + "minna-no-golf-4"),
        ("asia", C + "Asia SCAJ-20059 - front (small).jpg", "Asia", "SCAJ-20059, front", PSX + "covers/SCAJ-20059/SCAJ-20059-F-ALL.html"),
        ("korea", C + "Korea SCKA-20057 - full wrap (small).jpg", "Korea", "SCKA-20057, full cover, 2005", PSX + "covers/SCKA-20057/SCKA-20057-F-ALL.html"),
        ("europe", C + "Europe - official front (PEGI).jpg", "Europe", "Sony's clean front, 2005", PRESS),
        ("germany-front", C + "Germany - official front (USK).jpg", "Germany", "Sony's clean front, 2005", PRESS),
        ("australia", C + "Australia - official front (OFLC).jpg", "Australia", "Sony's clean front, 2005", PRESS),
        ("uk-front", C + "Europe SCES-52582 - UK front.jpg", "UK", "SCES-52582, front, 2005", PSX + "hires/SCES-52582/SCES-52582-F-ALL.html"),
        ("uk-back", C + "Europe SCES-52582 - UK back.jpg", "UK", "SCES-52582, back, 2005", PSX + "hires/SCES-52582/SCES-52582-B-ALL.html"),
        ("france-front", C + "Europe SCES-52582 - France front.jpg", "France", "SCES-52582, front, 2005", PSX + "covers/SCES-52582/SCES-52582-F-F.html"),
        ("france-back", C + "Europe SCES-52582 - France back.jpg", "France", "SCES-52582, back, 2005", PSX + "covers/SCES-52582/SCES-52582-B-F.html"),
        ("germany", C + "Europe SCES-52582 - Germany full wrap.jpg", "Germany", "SCES-52582, full cover, 2005", PSX + "hires/SCES-52582/SCES-52582-F-G.html"),
        ("spain", C + "Europe SCES-52582 - Spain full wrap.jpg", "Spain", "SCES-52582, full cover, 2005", PSX + "covers/SCES-52582/SCES-52582-F-S.html")]),
    ("## The Discs", '## THE MAGAZINE AD: "HOT SHOTS TIPS"', [
        ("disc-usa", C + "USA SCUS-97401 - disc.jpg", "North America", "SCUS-97401", PSX + "hires/SCUS-97401/SCUS-97401-D-ALL.html"),
        ("disc-japan", C + "Japan SCPS-15059 - disc.jpg", "Japan", "SCPS-15059", PSX + "hires/SCPS-15059/SCPS-15059-D-ALL.html"),
        ("disc-japan-best", C + "Japan the Best SCPS-19301 - disc.jpg", "Japan, the Best", "SCPS-19301", PSX + "hires/SCPS-19301/SCPS-19301-D-ALL.html"),
        ("disc-europe", C + "Europe SCES-52582 - disc.jpg", "Europe", "SCES-52582", PSX + "hires/SCES-52582/SCES-52582-D-ALL.html")]),
    ('## THE MAGAZINE AD: "HOT SHOTS TIPS"', None, [
        ("ad-1", "print ad/Hot Shots Tips - page 1 (Chaos).jpg", "Page 1", "PuttCrusher04 (Chaos), 2004", PSX + "hires/SCUS-97401/SCUS-97401-A-1.html"),
        ("ad-2", "print ad/Hot Shots Tips - page 2 (Brad).jpg", "Page 2", "BunkerBreaker007 (Brad), 2004", PSX + "hires/SCUS-97401/SCUS-97401-A-2.html")]),
    ("## OFFICIAL ART", None, [
        *((f"press-{n.split()[0].lower()}", f"{P}{f}.png", n, "Press disc, 2005", PRESS) for n, f in [
            ("Chaos", "Chaos celebrate"), ("Cougar", "Cougar Celebrate Pose"), ("Garuda", "Garuda celebrate"), ("Gonzo", "Gonzo Celebrate Pose"),
            ("Marion", "Marion (Cyndi) Celebrate Pose")]),
        ("logo", P + "Everybody's Golf logo.png", "European Logo", "Press disc, 2005", PRESS),
        *((f"wallpaper-{n}", f"{W}{n}-a_1280-1024.jpg", n.title(), "Wallpaper from mingol.net", ORG + "4-aimi-a-1280-1024") for n in
          "aimi gantetsu garuda kazuma ling mari marion oji prin sakura sean shark yumippe".split())]),
]


def host(url):
    return urlparse(url).netloc.removeprefix("www.")


def gallery(pictures, sizes):
    figures = []
    for name, _, title, details, source in pictures:
        w, h = sizes[name]
        for file in (f"{name}.webp", f"{name}-large.webp"):
            if not (OUT / file).is_file():
                raise SystemExit(f"missing picture: box-art/{file}")
        title, details = html.escape(title), html.escape(details)
        path = f"../../assets/img/box-art/{name}"
        figures.append(f'<figure style="--ar:{w / h:.3f}"><a class="frame" href="{path}-large.webp"><img src="{path}.webp" width="{w}" height="{h}" '
                       f'alt="{title}: {details}" loading="lazy"></a><figcaption><strong>{title}</strong><span>{details}</span>'
                       f'<span>Source: <a href="{source}">{host(source)}</a></span></figcaption></figure>')
    kind = pictures[0][0].split("-")[0]  # disc, ad and press rows have their own height in extra.css
    return f'<div class="gallery {kind}">{"".join(figures)}</div>\n'


def apply(pages):
    text, sizes = pages[PAGE], json.loads(SIZES.read_text())
    for heading, before, pictures in GALLERIES:
        anchor = before or heading
        if text.count(f"{anchor}\n") != 1:
            raise SystemExit(f"{PAGE}: heading not found once: {anchor}")
        block = f"{heading}\n\n{gallery(pictures, sizes)}"
        text = text.replace(f"{anchor}\n", f"{block}\n{before}\n" if before else block, 1)
    # Show the site instead of the whole address, now that the pictures come first.
    pages[PAGE] = re.sub(r'(<a href="(https?://[^"]+)">)https?://[^<]+</a>', lambda m: f"{m[1]}{host(m[2])}</a>", text)


def make(archive):
    from PIL import Image
    OUT.mkdir(parents=True, exist_ok=True)
    sizes = {}
    for _, _, pictures in GALLERIES:
        for name, file, *_ in pictures:
            picture = Image.open(archive / "15-history/box art and ads" / file)
            picture.draft("RGB", (2800, 2800))
            if picture.mode in ("RGBA", "LA", "P"):
                picture = picture.convert("RGBA")
                picture = Image.alpha_composite(Image.new("RGBA", picture.size, "white"), picture)
            picture = picture.convert("RGB")
            if name.startswith("press-") or name == "logo":  # trim the empty white border
                box = picture.convert("L").point(lambda v: 255 * (v < 245)).getbbox()
                pad = round(max(picture.size) * .02)
                picture = picture.crop((max(box[0] - pad, 0), max(box[1] - pad, 0), min(box[2] + pad, picture.width), min(box[3] + pad, picture.height)))
            large, small = picture.copy(), picture
            large.thumbnail((1500, 1200), Image.LANCZOS)
            small.thumbnail((800, 520), Image.LANCZOS)
            large.save(OUT / f"{name}-large.webp", quality=80, method=5)
            small.save(OUT / f"{name}.webp", quality=80, method=5)
            sizes[name] = small.size
    SIZES.write_text(json.dumps(sizes, indent=1) + "\n")


if __name__ == "__main__":
    make(Path(sys.argv[1]))
