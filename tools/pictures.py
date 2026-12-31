"""Pages built around pictures: courses, golfers and caddies, plus figures for other pages.

The pictures are small copies in docs/assets/img, made by make_pictures.sh.
"""
import csv
import html
import io
import json
import re
from collections import defaultdict
from pathlib import Path

import returning

DATA = Path(__file__).resolve().parent.parent / "data"
IMG = Path(__file__).resolve().parent.parent / "docs/assets/img"
TITLES = {"us": "North America", "jp": "Japan", "eu": "Europe and Korea"}
CAST_NOTE = '<p class="art">Pictures from the Items menu, enlarged with an AI upscaler. © 2004 Sony Computer Entertainment / Clap Hanz.</p>\n'
NOTE = '<p class="art">Art from the game, © 2004 Sony Computer Entertainment / Clap Hanz.</p>\n'

# Page -> [(heading the pictures go right under, [(file, alt text, caption)])]
FIGURES = {
    "guides/shot-system.md": [
        ("## THE SWING METER", [
            ("shots/meter.webp", "The swing meter at the bottom of the screen, with the club on the left and the ball on the right",
             "The meter, with the impact zones in pink and red under 0%")]),
        ("### IMPACT ICONS (0x60C780)", [
            ("shots/icon-clef.webp", "A treble clef in a speech bubble", "G clef"), ("shots/icon-note.webp", "One note in a speech bubble", "Single note"),
            ("shots/icon-double-note.webp", "Two joined notes in a speech bubble", "Double note"),
            ("shots/icon-skull.webp", "A skull in a spiky bubble", "Skull"),
            ("shots/clef-swing.webp", "A golfer hits the ball with a treble clef over their head", "A G clef shot in the opening movie")]),
        ("## ON-SCREEN SHOT INDICATORS", [
            ("shots/impact-zone.svg", "Nine boxes in a row: skull, three outer, exact, inner, two outer, skull",
             "The 2-frame inner and 7-frame outer zone described below, one box per frame")]),
        ("### LIE PERCENTAGE", [
            ("shots/lie.webp", "The ball icon with 97 to 100 percent under it", "Under the ball: the range. Yellow bar: spread. Blue bar: height.")]),
        ("## PUTTING", [
            ("shots/putting-grid.webp", "Jak putting on a green with a grid on it", "A 4.6 ft putt. The putting meter is purple.")]),
    ],
    "guides/early-builds.md": [
        ("## THE BEST ONES", [
            ("misc/early-allan.webp", "Ten models of Allan: dark-haired alpha versions and the blond final one", "Allan in the alpha and the final game"),
            ("misc/jak-2-outfit.webp", "Three models of Jak, the middle one in his Jak II outfit", "Jak's lost outfit")]),
    ],
}


def rows(path):
    return list(csv.DictReader(path.read_text(encoding="utf-8-sig").splitlines()))


def img(root, file, alt, extra=""):
    if not (IMG / file).is_file():
        raise SystemExit(f"missing picture: {file}")
    return f'<img src="{root}assets/img/{file}" alt="{html.escape(alt)}" loading="lazy"{extra}>'


def add_figures(pages):
    for page, places in FIGURES.items():
        for heading, pictures in places:
            if pages[page].count(f"{heading}\n") != 1:
                raise SystemExit(f"{page}: heading not found once: {heading}")
            figures = "".join(f'<figure>{img("../../", f, alt)}<figcaption>{html.escape(cap)}</figcaption></figure>'
                              for f, alt, cap in pictures)
            pages[page] = pages[page].replace(f"{heading}\n", f'{heading}\n\n<div class="pictures">{figures}</div>\n', 1)


# Wide pictures fill the card's height, so there's no empty space above the head. The number is where the head is, 0 (left) to 100.
WIDE = {"jp-aimi": 25, "us-amy": 25, "jp-yumippe": 40, "us-kayla": 65, "us-bertha": 50, "us-kaz": 50, "jp-gantetsu": 50, "jp-mari": 60, "jp-obaa": 50,
        "jp-sean": 40, "us-greg": 40, "eu-ratchet": 68, "us-ratchet": 68, "jp-bronson": 48, "us-chaos": 48, "jp-doggie": 55, "jp-leila": 0,
        "jp-nanako": 60, "jp-purin": 50, "jp-rose": 60, "jp-vader": 45, "jp-z": 48, "us-z": 48, "us-brad": 72, "us-hubert": 0, "us-lin": 50, "us-mel": 50}


def face(file, name):
    x = WIDE.get(file.split("/")[1].removesuffix(".webp"))
    return img("../../", file, name, "" if x is None else f' class="wide" style="object-position: {x}% 0"')


def tabs(parts):
    """One tab per version."""
    return "".join(f'=== "{TITLES[key]}"\n\n' + "".join(f"    {line}\n" if line else "\n" for line in text.splitlines()) + "\n"
                   for key, text in parts)


def picture(folder, version, name):
    """Europe and Korea reuse Japan's pictures for everyone but the four guest characters."""
    file = f"{folder}/{version}-{name.lower().replace(' ', '-')}.webp"
    return file if version != "eu" or (IMG / file).is_file() else None


# Names that aren't the same as the North American ones. The beta, demo and alpha use Wonderland too.
JAPAN_COURSES = {1: ("Sakura-yama Onsen C.C.", "さくら山温泉Ｃ．Ｃ．"), 7: ("Wonderland C.C.", "ワンダーランドＣ．Ｃ．"),
                 13: ("Matsukaze Golf Club", "松風ゴルフクラブ"), 14: ("Putt Golf Beginner", "パットゴルフ初級"),
                 15: ("Putt Golf Advanced", "パットゴルフ上級")}
COURSE_NOTES = {2: "In the beta and demo", 6: "In the beta and demo. In those and in Japan, hole 13 has different ground",
                7: "Also Wonderland in the American alpha, beta and demo. Japan's picture has the Statue of Liberty",
                11: "In the beta and demo", 13: "In the beta and demo",
                14: "In the beta and demo. Japan, the beta and the demo have holes 5 and 8 in each other's places"}


# How to get each course, from "discoveries" and "unlock conditions". The rest are Stage Trial courses (trial, course played, shop rounds).
FROM_START = (1, 6, 11, 13, 14)
TRIAL = {2: ("Student", "Kawana", 5), 9: ("National Amateur", "Aloha Beach", 5), 3: ("World Amateur", "Silk Road", 5),
         10: ("Pro", "Western Valley", 5), 4: ("Seeded Pro", "Blue Lagoon", 10), 8: ("National Champion", "Bagpipe Classic", 10),
         5: ("Major", "Wild Green", 10), 7: ("World Star", "United Forest", 10)}
TEXTS = {12: "Play 10 rounds on any course. Training and multiplayer don't count.",
         15: "Score 120 or more points in one round of minigolf."}


def course_slug(name):
    return name.lower().replace("c.c.", "").replace("g.c.", "").replace(".", "").strip().replace(" ", "-")


def how_to_get(number):
    if number in FROM_START:
        return "You have it from the start."
    if number in TEXTS:
        return TEXTS[number]
    trial, before, rounds = TRIAL[number]
    return f"Pass the {trial} Stage Trial, or play {rounds} rounds on {before} to put it in the shop."


def signs(source):
    """Hole -> signs, with how far along the hole they stand. The front tee is at the origin."""
    found = defaultdict(list)
    for r in rows(source):
        name = "Hole-in-one sign" if r["model"] == "hio" else "¥6,000,000 hole-in-one prize sign" if r["course"] == "12" else "Course sign"
        found[int(r["course"]), int(r["hole"])].append((name, (float(r["x"]) ** 2 + float(r["z"]) ** 2) ** .5 / .9144))
    return found


def where(yards, length):
    share = yards / length
    return "by the tee" if share < .3 else "by the green" if share > .75 else "along the way"


def ground(number, hole):
    """What a hole is made of, as a bar and in words, from data/hole-ground.csv (tools/hole_ground.py)"""
    with (Path(__file__).resolve().parent.parent / "data/hole-ground.csv").open(encoding="utf-8") as file:
        for r in csv.DictReader(file):
            if (int(r["course"]), int(r["hole"])) == (number, hole):
                shares = [(kind, int(r[kind])) for kind in ("fairway", "rough", "sand", "water", "green")]
                other = 100 - sum(share for _, share in shares)
                shares += [("other", other)] if other > 0 else []
                bar = "".join(f'<i class="{kind}" style="flex:{share}"></i>' for kind, share in shares if share)
                words = "<br>".join(f"{kind.capitalize()} {share}%" for kind, share in shares if share and kind != "green")
                return f'<br>Green {r["green length (ft)"]} × {r["green width (ft)"]} ft</p><div class="ground" aria-hidden="true">{bar}</div><p class="shares">{words}'
    return ""


KINDS = ("fairway", "rough", "sand", "water", "green")


def average_ground(number):
    """The average of a course's holes: {kind: %} with "other", and the green's length and width in feet. None if we didn't measure it."""
    with (Path(__file__).resolve().parent.parent / "data/hole-ground.csv").open(encoding="utf-8") as file:
        holes = [r for r in csv.DictReader(file) if int(r["course"]) == number]
    if not holes:
        return None
    mean = lambda key: sum(int(r[key]) for r in holes) / len(holes)
    shares = {kind: round(mean(kind), 1) for kind in KINDS}
    return shares | {"other": round(max(0, 100 - sum(shares.values())), 1)}, round(mean("green length (ft)")), round(mean("green width (ft)"))


def average_row(number):
    """The average hole, for the facts at the top of a course's page"""
    shares, length, width = average_ground(number)
    bar = "".join(f'<i class="{kind}" style="flex:{share}"></i>' for kind, share in shares.items() if share)
    words = ", ".join(f"{kind} {share:.0f}%" if share >= .5 else f"{kind} under 1%" for kind, share in shares.items() if share).capitalize()
    return "Average hole", f'<div class="ground" aria-hidden="true">{bar}</div>{words}'


def average_green(number):
    _, length, width = average_ground(number)
    return "Average green", f"{length} × {width} ft"


def compare_courses(names):
    """A table of every measured course's average hole. names: {number: name}"""
    lines = ["| Course | Fairway | Rough | Sand | Water | Green | Other | Green length | Green width |", "| --- " * 9 + "|"]
    for number, name in names.items():
        if found := average_ground(number):
            shares, length, width = found
            lines.append(f"| [{name}]({course_slug(name)}.md) | " + " | ".join(f"{x:.1f}%" for x in shares.values()) + f" | {length} ft | {width} ft |")
    return ("## Compare the Courses\n\nThe average hole of each course. Click a heading to sort by it.\n\n" + "\n".join(lines) + "\n\n"
            "The percentages are the ground within 20 yards of the fairway and the green, and of the straight line to the pin on par 3s, so water and woods farther away don't count. "
            "**Other** is mostly paths, tees and rock. A green's length is how deep it is from the tee. We didn't measure the minigolf holes.\n\n")


def add_ground(page, table):
    """The Hole Info page and its CSV, with the ground of every hole. The minigolf holes weren't measured, so they stay blank."""
    with (Path(__file__).resolve().parent.parent / "data/hole-ground.csv").open(encoding="utf-8") as file:
        found = {(r["course"], r["hole"]): [r["green length (ft)"], r["green width (ft)"], *(r[k] + "%" for k in ("fairway", "rough", "sand", "water", "green")),
                                            f"{100 - sum(int(r[k]) for k in ('fairway', 'rough', 'sand', 'water', 'green'))}%"] for r in csv.DictReader(file)}
    heads = ["green length (ft)", "green width (ft)", "fairway", "rough", "sand", "water", "green", "other"]
    more = lambda course, hole: found.get((course, hole), [""] * len(heads))
    if heads[0] in page:
        raise SystemExit("Hole Info already has the ground")
    lines = []
    for line in page.splitlines():
        cells = [c.strip() for c in line.strip("|").split("|")]
        if line.startswith("| course |"):
            line = "| course | hole | par | handicap | regular tee (yards) | back tee (yards) | " + " | ".join(heads) + " |"
        elif line.startswith("| ---"):
            line = line[6:] + " --- |" * len(heads)
        elif line.startswith("| "):
            line = "| " + " | ".join(cells[1:] + more(cells[0], cells[2])) + " |"   # without the course's number
        lines.append(line)
        if line.startswith("[Download"):
            lines += ["", "Click a heading to sort by it. Lengths are in a straight line from tee to pin, and handicap 1 is the hardest hole on its course. "
                      "The percentages are the ground within 20 yards of the fairway and the green, and of the straight line to the pin on par 3s. "
                      "**Other** is mostly paths, tees and rock. We didn't measure the minigolf holes. Every hole's map is on its [course's page](../game/courses/index.md)."]
    rows = list(csv.reader(table.lstrip("\ufeff").splitlines()))
    out = io.StringIO()
    csv.writer(out, lineterminator="\n").writerows([rows[0] + [h + " (%)" if "(" not in h else h for h in heads]] + [r + [c.rstrip("%") for c in more(r[0], r[2])] for r in rows[1:]])
    return "\n".join(lines) + "\n", out.getvalue()


GROUND_NOTE = (" The bar and the percentages are the ground within 20 yards of the fairway and the green, and of the straight line to the pin on par 3s. "
               "**Other** is mostly paths, tees and rock. A green's first number is its length as you see it from the tee, and the second is its width.")


def course_page(number, name, group, keys, boards, wind, near):
    regular, back = keys
    mini = number > 13

    def number_of(row, key):
        return int(row[key] or 0)

    def line(label, part):
        return (f'<tr class="sum"><td>{label}</td><td>{sum(number_of(r, "par") for r in part)}</td>'
                + ("" if mini else "".join(f"<td>{sum(number_of(r, k) for r in part):,}</td>" for k in keys)) + '<td></td>' + ("" if mini else "<td></td>") + "</tr>")
    table, maps = [], []
    for r in group:
        hole, par = int(r["hole"]), r["par"]
        sign = "<br>".join(f"{n}, {where(d, number_of(r, regular))}" for n, d in boards.get((number, hole), ()))
        yards = "" if mini else f"<td>{r[regular]}</td><td>{r[back]}</td>"
        table.append(f'<tr><td><a href="#hole-{hole}">{hole}</a></td><td><span class="par p{par}">{par}</span></td>{yards}'
                     f'<td>{r["handicap (stroke index)"]}</td>' + ("" if mini else f"<td>{sign}</td>") + "</tr>")
        about = f"Par {par}" + ("" if mini else f", {r[regular]} yards<br>{r[back]} from the back tee" + ground(number, hole))
        maps.append(f'<div class="card map" id="hole-{hole}"><p class="flag p{par}"><strong>Hole {hole}</strong></p>'
                    f'{img("../../../", f"maps/{number:02}-{hole:02}.webp", f"Map of hole {hole}, green at the top")}<p>{about}</p></div>')
        if hole == 9 and len(group) == 18:
            table.append(line("Out", group[:9]))
    if len(group) == 18:
        table.append(line("In", group[9:]))
    table.append(line("Total", group))
    facts = [("Holes", str(len(group))), ("Par", str(sum(number_of(r, "par") for r in group)))]
    if not mini:
        facts += [(label, f"{sum(number_of(r, k) for r in group):,} yards") for label, k in (("Regular tees", regular), ("Back tees", back))]
    if average_ground(number):
        facts += [average_row(number), average_green(number)]
    facts.append(("How to get it", how_to_get(number)))
    if number in returning.COURSES:
        facts.append(returning.row(returning.COURSES, number, "../../returning/"))
    if wind:
        facts.append(('<a href="../../../guides/wind-guide/">Wind</a>, m/s (average)', ", ".join(f"{s} {w}" for s, w in zip(("spring", "summer", "fall", "winter"), wind)).capitalize()))
    if number in JAPAN_COURSES:
        facts.append(("In Japan", '{} <span lang="ja">({})</span>'.format(*JAPAN_COURSES[number])))
    if number in COURSE_NOTES:
        facts.append(("Versions", COURSE_NOTES[number]))
    head = "<tr><th>Hole</th><th>Par</th>" + ("" if mini else "<th>Regular tees</th><th>Back tees</th>") + "<th>Handicap</th>" + ("" if mini else "<th>Signs</th>") + "</tr>"
    note = ("Handicap 1 is the hardest hole." if mini else
            "Lengths are in yards, in a straight line from tee to pin. Handicap 1 is the hardest hole. The signs are the billboards standing on the hole.")
    links = "".join(f'<a class="md-button" href="../{course_slug(n)}/">{a}{html.escape(n)}{b}</a>' for n, a, b in near if n)
    return (f'---\nhide: [toc]\n---\n\n# {name}\n\n<div class="scenery" style="background-image:url(../../../assets/img/courses/{number:02}.webp)"></div>\n\n<div class="course-top">{img("../../../", f"courses/{number:02}.webp", name)}'
            f'<table class="facts">{"".join(f"<tr><th>{a}</th><td>{b}</td></tr>" for a, b in facts)}</table></div>\n\n'
            f'## Holes\n\n<table class="holes">{head}{"".join(table)}</table>\n\n{note}\n\n'
            f'## Hole maps\n\nMade from the game\'s ground data, with the green at the top. Light green is the fairway, tan is most likely sand and blue is water. '
            f'The small squares are most likely the tees.{"" if mini else GROUND_NOTE}\n\n<div class="cards maps">{"".join(maps)}</div>\n\n<p class="course-links">{links}</p>\n\n{NOTE}')


def courses(source, wind_text):
    """The course list, plus one page for each course."""
    holes = defaultdict(list)
    for row in rows(source):
        name = row["course name"] + ("." if row["course name"].endswith((".C", "C.C")) else "")
        holes[int(row["course"]), name].append(row)
    keys = [next(k for k in next(iter(holes.values()))[0] if k.startswith(f"length {t}")) for t in ("regular", "back")]
    winds = {m[1].strip(): re.split(r"  +", m[2].strip()) for m in
             re.finditer(r"^ *([A-Z][A-Za-z. ]+?)  +((?:\d-\d \(\d\.\d\) *){4})$", wind_text, re.M)}
    boards, pages, cards, order = signs(DATA / "billboards.csv"), {}, [], sorted(holes)
    for at, (number, name) in enumerate(order):
        group = holes[number, name]
        wind = next((w for n, w in winds.items() if name.startswith(n)), None)
        if len(group) not in (9, 18) or (wind is None) != (number > 13):
            raise SystemExit(f"{name}: {len(group)} holes, wind {wind}")
        before, after = (order[k][1] if 0 <= k < len(order) else "" for k in (at - 1, at + 1))
        pages[f"game/courses/{course_slug(name)}.md"] = course_page(
            number, name, group, keys, boards, wind, ((before, "« ", ""), (after, "", " »")))
        length = "" if number > 13 else f"<br>{sum(int(r[keys[0]]) for r in group):,} yards"
        cards.append(f'<a class="card button" href="{course_slug(name)}/">{img("../../", f"courses/{number:02}.webp", name)}'
                     f'<strong>{html.escape(name)}</strong><span>{len(group)} holes, par {sum(int(r["par"]) for r in group)}{length}</span></a>')
    pages["game/courses/index.md"] = (
        "---\nhide: [toc]\n---\n\n# Courses\n\nPick a course to see every hole: maps, par, distances, handicaps and signs.\n\n"
        '<div class="cards">' + "\n".join(cards) + "</div>\n\n"
        "Every full version has the same 15 courses. Japan has its own names for five of them. The names and numbers here are from the North American game. "
        "The [hole table](../../tables/hole-info.md) has all the holes in one list.\n\n" + compare_courses({n: name for n, name in order}) + NOTE)
    return pages


def grade(value, steps):
    return next(letter for letter, limit in zip("ABCDE", (*steps, None)) if limit is None or value >= limit)


def grades(g):
    """The letters the game shows, worked out from its real numbers. Lower control is better."""
    good = [k.title() for k in ("rough", "sand", "rain", "approach") if g[k] > 0] + ["Curve"] * (g["curve"] >= 1.2)
    bad = [k.title() for k in ("rough", "sand", "rain", "approach") if g[k] < 0] + ["Curve"] * (g["curve"] <= .8)
    return {"name": g["name"], "power": grade(g["power"], (1.13, 1.08, 1.04, 1.0)), "control": grade(-g["control"], (-.65, -.9, -1.2, -1.3)),
            "impact": grade(g["impact"], (1.2, 1.1, .95, .8)), "spin": grade(g["spin"], (1.15, 1.1, 1.0, .9)),
            "carry (standard clubs)": str(round(230 * g["power"] - .001)), "good at": " / ".join(good), "bad at": " / ".join(bad)}


# Japanese golfers who share a model with someone elsewhere.
SAME = {"Purin": "Prin in Europe", "Musashi": "Sam in North America", "Sakura": "Misaki in North America",
        "Bronson": "Chaos everywhere else", "Doggie": "Doggy in Europe", "Leila": "Layla in Europe", "Nanako": "Billie in Europe",
        "Gonzou": "Gonzo in Europe", "Rin": "Lin in Europe", "Hitomi": "Only in Japan", "Sylvia": "Only in Japan"}
BETA = ("Phoebe", "Sam", "Regis", "Mel", "Tiffany", "T-Bone")


def golfers(source):
    us, versions = rows(source), json.loads((DATA / "version-golfers.json").read_text())
    japan, europe = ([grades(g) for g in versions[k]] for k in ("japan", "europe"))
    # The first 12 places have the same numbers in every version, so the letters must come out the same as the game's.
    keys = ("power", "control", "impact", "spin", "carry (standard clubs)", "good at", "bad at")
    for a, b in [*zip(us[:12], japan), *zip(us[:12], europe), (us[23], europe[13]), (us[22], europe[14])]:
        if any(a[k] != b[k] for k in keys):
            raise SystemExit(f"grades differ from the game's: {a} {b}")
    old = {e["name"]: j["name"] for j, e in zip(japan, europe) if j["name"] != e["name"] and e["name"] not in ("Jak", "Ratchet")}

    def cards(version, people):
        out = []
        for r in people:
            name = r["name"]
            file = picture("golfers", version, name) or f"golfers/jp-{old.get(name, name).lower()}.webp"
            extra = "".join(f"<br>{label}: {html.escape(r[key])}" for key, label in (("good at", "Good at"), ("bad at", "Bad at")) if r[key])
            who = SAME.get(name) if version == "jp" else f"{old[name]} in Japan" if version == "eu" and name in old else None
            stats = " ".join(f"<span>{label} <b>{r[key]}</b></span>" for key, label in
                             (("power", "Power"), ("control", "Control"), ("impact", "Impact"), ("spin", "Spin")))
            out.append(f'<div class="card person">{face(file, name)}<p><strong>{html.escape(name)}</strong></p>'
                       f'<p class="stats">{stats}</p><p>{r["carry (standard clubs)"]} yards{extra}</p>'
                       + (f'<p class="art">{who}</p>' if who else "") + "</div>")
        return '<div class="cards small">' + "\n".join(out) + "</div>\n"

    return ("---\nhide: [toc]\n---\n\n# Golfers\n\nEvery version has 24 golfers. The yards are their carry with standard clubs.\n\n" + tabs((
        ("us", "The [exact numbers](#exact-numbers) are below, and [unlock conditions](../guides/unlock-conditions.md) says how to get them. "
               f"The beta and demo only have {', '.join(BETA[:-1])} and {BETA[-1]}. "
               "[Some stats changed](../guides/beta-differences.md#golfer-stats) after them.\n\n" + cards("us", us)),
        ("jp", "*Minna no Golf 4*. The names are the ones in our [English patch](../mods/mng4-english-patch.md). "
               "The first 12 have the same stats as the first 12 in North America.\n\n" + cards("jp", japan)),
        ("eu", "*Everybody's Golf*, and *Everybody's Golf 4* in Korea. Jak and Ratchet took the places of Hitomi and Sylvia. "
               "Everyone else is from the Japanese game, some with a new name.\n\n" + cards("eu", europe)))) + CAST_NOTE)


# Shop stage for each caddie, from "discoveries", section on the shop. The others are there from the start.
RANKS = ["Rookie", "Student", "National Amateur", "World Amateur", "Pro", "Seeded Pro", "National Champion", "Major", "World Star", "King"]
# The other way to get each one: a Tournament prize from this rank, or Mochi's own rule. From "tournament prizes" and "discoveries".
PRIZE = {"Sophie": 3, "Simon": 4, "Kayla": 5, "Clank": 5, "Kaz": 8, "Daxter": 8}
STAGE = {"Sophie": 4, "Simon": 5, "Kayla": 6, "Clank": 6, "Mochi": 7, "Kaz": 9, "Daxter": 9}
JAPAN_CADDIES = {"Mari": "", "Aimi": "", "Yumippe": "Yumi in Europe", "Sean": "Greg in North America", "Ozzie": "Simon everywhere else",
                 "Sandy": "", "Gantetsu": "Kaz in North America, Arthur in Europe", "Butch": "Only in Japan", "Obaa": "Only in Japan",
                 "Pipo Monkey": "From Ape Escape"}
EUROPE_CADDIES = {"Mari": "Mari", "Aimi": "Aimi", "Yumi": "Yumippe", "Sean": "Sean", "Simon": "Ozzie", "Sandy": "Sandy",
                  "Arthur": "Gantetsu", "Daxter": None, "Clank": None, "Pipo Monkey": "Pipo Monkey"}


def caddies(source, stages_text):
    stated = ", ".join(f"{n} {s}" for n, s in STAGE.items())
    if stated not in " ".join(stages_text.split()):
        raise SystemExit("caddie shop stages no longer match discoveries.txt")

    def card(file, name, text):
        return (f'<div class="card person">{face(file, name)}<p><strong>{name}</strong></p>'
                + (f"<p>{text}</p>" if text else "") + "</div>")

    us = []
    for name in (r["name"] for r in rows(source)):
        how = "Yours from the start"
        if name in STAGE:
            other = f"a Tournament prize from {RANKS[PRIZE[name]]}" if name in PRIZE else "chip in for birdie or better twice in one round"
            how = f"In the shop from {RANKS[STAGE[name]]}, or {other}"
        talk = (f'<a href="../../guides/caddie-dialogue-trees/#{name.lower()}">What {name} says</a>' if name != "Mochi"
                else "Mochi only barks and whines")
        us.append(card(f"caddies/us-{name.lower()}.webp", name, f"{how}<br>{talk}"))
    japan = [card(picture("caddies", "jp", n), n, text) for n, text in JAPAN_CADDIES.items()]
    europe = [card(picture("caddies", "eu", n) or picture("caddies", "jp", j), n, f"{j} in Japan" if j and j != n else "")
              for n, j in EUROPE_CADDIES.items()]

    def grid(cards):
        return '<div class="cards small">' + "\n".join(cards) + "</div>\n"
    return ("---\nhide: [toc]\n---\n\n# Caddies\n\nEvery version has 10 caddies. Nothing found in the North American game's code lets a caddie change your shot, "
            "but their lines can [give the result away](../guides/caddie-dialogue-trees.md).\n\n" + tabs((
                ("us", "The beta and demo only have Amy, Bertha, Kayla and Greg.\n\n" + grid(us)),
                ("jp", "*Minna no Golf 4*. The names are the ones in our [English patch](../mods/mng4-english-patch.md).\n\n" + grid(japan)),
                ("eu", "*Everybody's Golf*, and *Everybody's Golf 4* in Korea. Daxter and Clank took the places of Butch and Obaa.\n\n" + grid(europe))))
            + CAST_NOTE)


def index():
    return f"""# The game

## Every version

| Version | Name | Released | Golfers | Caddies | Courses | Online |
| --- | --- | --- | --- | --- | --- | --- |
| Japan | Minna no Golf 4 | Nov 27, 2003 | 24 | 10 | 15 | No |
| North America | Hot Shots Golf Fore! | Aug 17, 2004 | 24 | 10 | 15 | Yes |
| Europe | Everybody's Golf | Sep 23, 2005 | 24 | 10 | 15 | Yes |
| Korea | Everybody's Golf 4 | Jan 19, 2006 | 24 | 10 | 15 | No |

[Version differences](../guides/version-differences.md) covers stats, courses, timing and music. The dates are from the [timeline](../history/timeline.md).

## Early builds

| Build | Made | Golfers | Caddies | Courses |
| --- | --- | --- | --- | --- |
| American alpha | May 7, 2004 | 24 | 10 | 15 |
| American Public Beta | Jun 9, 2004 | 6 | 4 | 5 |
| American demo | Jun 17, 2004 | 6 | 4 | 5 |
| American late beta | Jul 5, 2004 | 24 | 10 | 15 |
| European beta | Jun 16, 2005 | 4 | 3 | 3 |

See [early builds](../guides/early-builds.md) and [beta differences](../guides/beta-differences.md) for what changed.
"""
