"""Write docs/game/animals.md from data/creature-places.json: every animal, vehicle and sound, and the holes that load it.

Usage: python tools/animals.py
The data was read from the North American disc: the models that each hole's file has, for each season.
"""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PICTURES = ROOT / "docs/assets/img"
COURSES = ("Mt. Sakura|Aloha Beach|Western Valley|Bagpipe Classic|United Forest|Northern Fox|Day Dream|Wild Green|Silk Road|Blue Lagoon"
           "|Fujizakura|Kawana Hotel|Samurai|Mini Golf 1|Mini Golf 2").split("|")
SLUGS = ("mt-sakura|aloha-beach-resort|western-valley|bagpipe-classic|united-forest|northern-fox|day-dream|wild-green|silk-road-classic|blue-lagoon"
         "|fujizakura|kawana-hotel|samurai-golf-club|mini-golf-1|mini-golf-2").split("|")
SEASONS = "spring|summer|fall|winter".split("|")
GROUPS = [("Strange Sights", ["c-03", "c-01", "c-02", "c-04", "ba-15"]), ("Land Animals", ["ba", "sa"]), ("Birds", ["b"]),
          ("Water Animals", ["f"]), ("Insects", ["i"])]
NOTES = {"c-01": "It looks a lot like the Flatwoods Monster, a famous West Virginia UFO story.", "c-02": "A water spirit from Japanese folklore.",
         "c-03": "The UFO is on the same hole.", "c-04": "He's also in a capsule."}
ALSO = {"m-35": "capsule-pirate-ship", "m-34": "capsule-super-jet", "m-37": "capsule-parasailer", "m-29": "capsule-mystery-train",
        "m-45": "capsule-balloon", "c-05": "capsule-tumbleweed"}


def where(d, brief=8):
    """Course links with hole numbers, or just the courses when there are many holes."""
    many = sum(map(len, d["holes"].values())) > brief
    links = []
    for course, holes in d["holes"].items():
        name = COURSES[int(course) - 1]
        numbers = "" if many else " " + ", ".join(holes)
        links.append(f'<a href="../courses/{SLUGS[int(course) - 1]}/">{name}</a>{numbers}')
    return "; ".join(links) if not many else ", ".join(links)


def when(d):
    seasons = sorted({s for course, hs in d["holes"].items() if int(course) < 14 for ss in hs.values() for s in ss})
    parts = []
    if 0 < len(seasons) < 4:
        names = [SEASONS[s] for s in seasons]
        parts.append((" and ".join([", ".join(names[:-1])] * (len(names) > 1) + names[-1:])).capitalize())
    if d["weather"] == ["110"]:
        parts.append("Not in the rain")
    elif d["weather"] == ["011"]:
        parts.append("Not in clear weather")
    return ". ".join(parts)


def card(code, d):
    lines = [where(d), when(d), NOTES.get(code, "")]
    picture = next(p for p in (f"animals/{code}a.webp", f"animals/{code}.webp") if (PICTURES / p).is_file()) if code in ("b-07", "b-08", "b-09", "b-10") else f"animals/{code}.webp"
    return (f'<div class="card item animal"><img src="../../assets/img/{picture}" alt="{html.escape(d["name"])}" loading="lazy">'
            f'<p><strong>{html.escape(d["name"])}</strong></p>' + "".join(f"<p>{x}</p>" for x in lines if x) + "</div>")


def main():
    data = json.loads((ROOT / "data/creature-places.json").read_text())
    out, used = [], set()
    for title, prefixes in GROUPS:
        cards = [card(c, d) for c, d in sorted(data.items(), key=lambda x: x[1]["name"]) if (c in prefixes or c.split("-")[0] in prefixes)
                 and c not in used and (PICTURES / f"animals/{c}.webp").is_file() and not used.add(c)]
        out.append(f'## {title}\n\n<div class="cards small">' + "\n".join(cards) + "</div>\n")
    rest = {c: d for c, d in data.items() if c not in used and d["name"]}
    things = sorted((d["name"], c, d) for c, d in rest.items() if not c.startswith("v-"))
    sounds = sorted((d["name"].removeprefix("Sound - ").capitalize(), c, d) for c, d in rest.items() if c.startswith("v-"))
    picture = lambda c: f'<img class="mini" src="../../assets/img/items/{ALSO[c]}.webp" alt="" loading="lazy"> ' if c in ALSO else ""
    table = lambda head, rows: f"| {head} | Where | When |\n| --- | --- | --- |\n" + "\n".join(f"| {picture(c)}{n} | {where(d)} | {when(d)} |" for n, c, d in rows)
    unnamed = sum(not d["name"] for d in data.values())
    page = f"""# Course Animals

Animals, vehicles and a few odd things live on the courses. This page lists all the ones we could name in the North American game, and where to look for them.

The numbers are holes. A hole's file has everything that can show up there, but it won't always be there or in view. Seasons are from those files too. The rain notes are from the names of the models.

{chr(10).join(out)}
## Vehicles and Other Things

The ones with pictures are also [capsules](items.md#capsules) you can collect.

{table("Thing", things)}

## Sounds Without a Model

You can hear these, but there's nothing to see.

{table("Sound", sounds)}

{unnamed} more things are in the course files, but we haven't worked out what they are.

<p class="art">Art from the game, © 2004 Sony Computer Entertainment / Clap Hanz.</p>
"""
    (ROOT / "docs/game/animals.md").write_text(page, encoding="utf-8")
    print(len(used), "animals,", len(things), "things,", len(sounds), "sounds,", unnamed, "unnamed")


main()
