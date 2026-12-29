"""Cut the item pictures out of the game's Items menu and write docs/game/items.md.

Usage: python tools/items.py "<archive folder>"   (needs Pillow; only needed when the page changes)
Prices come from the shop price table. The rules match the "Shop" and "Special Rewards" discovery pages.
"""
import csv
import html
import sys
from pathlib import Path

from PIL import Image

DOCS = Path(__file__).resolve().parent.parent / "docs"
RANKS = "Rookie|Student|National Amateur|World Amateur|Pro|Seeded Pro|National Champion|Major|World Star|King".split("|")
start = "Yours from the start."

# name: (sheet, column, row, what it does, how to get it: a rank number, or text)
CLUBS = {
    "Standard": (0, 0, "No strengths or weaknesses.", start),
    "Everybody's": (1, 0, "The Easy Mode club. You only choose the direction and the power. Shorter shots.", "Turn on Easy Mode before a round. Not in VS Mode."),
    "Beginners": (2, 0, "Bigger impact zone, but shorter shots.", start),
    "Big Air": (3, 0, "Longer shots, but a smaller impact zone.", 1),
    "Pin Hole": (0, 1, "Straighter shots, but a smaller impact zone.", 3),
    "Turbo Spin": (1, 1, "More spin, but a smaller impact zone.", 0),
    "Infinity": (2, 1, "Longer, straighter and more spin, but a smaller impact zone.", 5),
    "100t Hammer": (3, 1, "The longest shots, but less straight, with less spin and a smaller impact zone.", 2),
}
BALLS = {
    "Standard": (0, 0, "No strengths or weaknesses.", start),
    "Beginners": (1, 0, "Bigger impact zone, but slightly shorter shots.", 1),
    "Big Air": (2, 0, "Longer shots, but less straight.", 2),
    "Pin Hole": (3, 0, "Straighter shots, but less curve.", 4),
    "Turbo Spin": (4, 0, "More spin, but less straight.", 4),
    "Infinity": (0, 1, "Longer, straighter and more spin, but less curve.", 8),
    "Straight": (1, 1, "Cancels the golfer's natural draw or fade.", 0),
    "Sidespin": (2, 1, "More curve, but less straight.", 3),
}
CAPSULES = [      # name, where it shows up, course and score, back tees, rounds
    ("Macaw", "A wild bird with red wings. Sometimes seen at Blue Lagoon.", "Blue Lagoon", 7, False, 5),
    ("Tumbleweed", "Grass that moves like an animal. Sometimes seen at Western Valley.", "Western Valley", 10, False, 10),
    ("Pirarucu", "A giant freshwater fish. Sometimes seen at Wild Green.", "Wild Green", 5, True, 5),
    ("Pirate Ship", "Shows up in bad weather.", "Blue Lagoon", 7, True, 5),
    ("Panda", "Sometimes seen at Silk Road.", "Silk Road", 7, False, 10),
    ("Hippo", "A huge body and a big mouth.", "Wild Green", 5, False, 5),
    ("Hermit", "Flies across the sky on a cloud. Sometimes seen at Silk Road.", "Silk Road", 10, True, 5),
    ("Super Jet", "A supersonic plane. Sometimes seen at United Forest.", "United Forest", 7, False, 10),
    ("Parasailer", "A toy that glides through the air. Sometimes seen at Aloha Beach.", "Aloha Beach", 12, False, 10),
    ("Mystery Train", "Travels through space on rails of light. Sometimes seen at Day Dream.", "Day Dream", 5, True, 5),
    ("Balloon", "Balloons floating across the sky.", "Day Dream", 5, False, 5),
]
tip = "Shows one of the five tips on the Items screen."
before = lambda n: f"In the shop once you have Hot Tip {n}."
EXTRAS = {
    "Wallpaper Set 1": (8, 0, 0, "More menu backgrounds.", 0),
    "Wallpaper Set 2": (8, 1, 0, "More menu backgrounds.", 4),
    "HSG CD/Music": (8, 2, 0, "Play the game's music in Options.", 5),
    "HSG CD/Voice": (8, 3, 0, "Play the golfers' voices.", (8, "Or win in VS Mode after beating every golfer.*")),
    "HSG Rules": (8, 0, 1, "Special rules for multiplayer, such as Sand Trap +2.", (1, "Or win in VS Mode after beating 3 golfers.*")),
    "Hecklets": (8, 1, 1, "Press L2 or R2 to jeer at other players.", (2, "Or win in VS Mode after beating 5 golfers.*")),
    "Voice Changer": (8, 2, 1, "Move an analog stick while jeering to change the voice.", (8, "Or win in VS Mode after beating 5 golfers on Hard.*")),
    "Landing Grid": (8, 3, 1, "Shows a grid around the cursor where the ball lands.", 7),
    "Extra Video": (8, 0, 2, "Lets you keep more Super Shots.", 6),
    "Replay Cam A": (8, 1, 2, "One more replay camera.", 3),
    "Replay Cam B": (8, 2, 2, "One more replay camera.", 6),
    "Replay Cam C": (8, 3, 2, "One more replay camera.", (8, "Or chip in for par or better, with chip-ins saved on 4 other courses.")),
    "Extra Pose Cam": (9, 0, 0, "One more victory pose camera.", (9, "Or make a hole-in-one.")),
    "Extra Swing Cam": (9, 1, 0, "One more camera while you set up a shot.", (9, "Or make a double eagle.")),
    "Hot Tip 1": (9, 2, 0, tip, 0),
    "Hot Tip 2": (9, 3, 0, tip, before(1)),
    "Hot Tip 3": (9, 0, 1, tip, before(2)),
    "Hot Tip 4": (9, 1, 1, tip, before(3)),
    "Hot Tip 5": (9, 2, 1, tip, before(4)),
    "Menu Character Phoebe": (9, 3, 1, "Puts Phoebe in the menus.", (1, "Or finish any course 5 under or better.")),
    "Menu Character Brad": (9, 0, 2, "Puts Brad in the menus.", (3, "Or beat Brad in VS Mode.")),
    "Menu Character Renee": (9, 1, 2, "Puts Renee in the menus.", (5, "Or beat Renee in VS Mode.")),
    "Pinch-hit Coupon": (9, 3, 2, "The computer plays a VS Mode round for you. Using more makes it stronger.", 0),
}


def get(how):
    if isinstance(how, tuple):
        return get(how[0]) + " " + how[1]
    return how if isinstance(how, str) else "In the shop from the start." if how == 0 else f"In the shop from {RANKS[how]} rank."


def main():
    menu = Path(sys.argv[1]) / "02-images/menu/2D"
    out = DOCS / "assets/img/items"
    out.mkdir(parents=True, exist_ok=True)
    with (DOCS / "downloads/shop-prices.csv").open(encoding="utf-8-sig") as f:
        prices = {r["item"]: r["price (points)"] for r in csv.DictReader(f)}

    def card(sheet, size, column, row, top, file, name, item, does, how):
        w, h = size
        with Image.open(menu / f"item_{sheet:02d}.png") as im:
            im.convert("RGBA").crop((column * w, top + row * h, (column + 1) * w, top + (row + 1) * h)).save(out / f"{file}.webp", lossless=True)
        price = prices[item]
        cost = f"<br><b>{int(price):,} points</b>" if price.isdigit() else ""
        e = html.escape
        return (f'<div class="card item"><img src="../../assets/img/items/{file}.webp" width="{w}" height="{h}" alt="{e(name)}" loading="lazy">'
                f"<p><strong>{e(name)}</strong>{cost}</p><p>{e(does)}</p><p>{e(get(how))}</p></div>")

    slug = lambda s: s.lower().replace("'", "").replace("/", "-").replace(" ", "-")
    grid = lambda cards: '<div class="cards small">' + "\n".join(cards) + "</div>"
    clubs = [card(2, (128, 144), c, r, 0, "club-" + slug(n), n, n + " Club", d, h) for n, (c, r, d, h) in CLUBS.items()]
    balls = [card(2, (96, 112), c, r, 288, "ball-" + slug(n), n, n + " Ball", d, h) for n, (c, r, d, h) in BALLS.items()]
    capsules = [card(7, (128, 128), i % 4, i // 4, 0, "capsule-" + slug(n), f"{i + 1:02d} {n}", f"Capsule {i + 1:02d}", d,
                     f"Finish {course} {score} under or better{' from the back tees' if back else ''}, or play {rounds} rounds there"
                     f"{' from the back tees' if back else ''} to put it in the shop.")
                for i, (n, d, course, score, back, rounds) in enumerate(CAPSULES)]
    extras = [card(s, (128, 128), c, r, 0, slug(n), n, n, d, h) for n, (s, c, r, d, h) in EXTRAS.items()]
    (DOCS / "game/items.md").write_text(f"""# Items

Every club, ball, capsule and extra in the North American game. The pictures are from the game's own Items menu.

You buy items with the points you earn in single player. New stock comes in as your [Tournament rank](../guides/tournament-prizes.md) goes up. [Passwords](../guides/passwords.md) and [Tournament prizes](../guides/tournament-prizes.md) can also give you some of these early.

## Clubs

Clubs for sale also come in A-class and Special versions, which are stronger. Each one needs the class below it first. The rank here is for the B-class club. The exact numbers are in [club and ball stats](../tables/club-and-ball-stats.md), and the ranks for the other classes are in [shop stock](../guides/discoveries/shop-and-stage-trials.md#normal-shop-stock).

{grid(clubs)}

## Balls

{grid(balls)}

## Capsules

Each capsule has a model of something you can see out on the courses. VS Mode and minigolf don't count towards the scores.

{grid(capsules)}

## Extras

{grid(extras)}

\\* Phoebe, Mike, Mel and Tiffany don't count, because you start with them.

The five Hot Tips cover loyalty, rising shots, homing shots, stronger Super Backspin and Super Topspin, and Spiral Putts. The [shot system](../guides/shot-system.md) guide explains the shots.

## Costumes, Caddies and Courses

The shop sells these too. See [golfers](golfers.md), [caddies](caddies.md) and [courses](courses/index.md) for pictures and how to get each one, and [shop prices](../tables/shop-prices.md) for the full price list.
""", encoding="utf-8")
    print(len(clubs), len(balls), len(capsules), len(extras), "items")


main()
