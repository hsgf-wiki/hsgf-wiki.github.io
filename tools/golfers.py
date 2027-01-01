"""Make a page for each golfer (docs/game/golfers/) and link the cards on docs/game/golfers.md to them.

The numbers come from the site's own tables, the voices from docs/downloads/voice-cast.csv and the rounds from the leaderboards, so run this after tools/leaderboard.py.

Usage: python tools/golfers.py
"""
import collections
import csv
import html
import json
import re
from pathlib import Path

import caddies
import characters
import leaderboard as boards
import returning

ROOT = Path(__file__).parents[1]
DOCS = ROOT / "docs"
OUT = DOCS / "game/golfers"
CLUBS = "1W 3W 4W 5W 3I 4I 5I 6I 7I 8I 9I PW SW".split()
ROUNDS = 10


def rows(name):
    with open(DOCS / f"downloads/{name}.csv", encoding="utf-8", newline="") as file:
        return list(csv.reader(file))


def slug(name):
    return name.lower()


def table(facts):
    return '<table class="facts">' + "".join(f"<tr><th>{a}</th><td>{b}</td></tr>" for a, b in facts if b) + "</table>"


def numbers(name, japan, raw):
    """The exact numbers behind the letters: [(label, value)]"""
    if name in raw:
        r = raw[name]
        marks = {"good": "good", "bad": "bad", "": "normal"}
        return [("Power", r["power"]), ("Driver", f'{r["driver carry (230 x power)"]} yards'), ("Control", f'{r["control (lower = straighter)"]} (lower is straighter)'),
                ("Impact", r["impact"]), ("Spin", r["spin"]), ("Curve", r["curve"]), ("Shot shape", r["shot shape"]),
                *((x.title(), marks[r[x]]) for x in ("rough", "sand", "rain", "approach")),
                ("Power shots", f'{r["power shots"]}, or {r["power shots at full loyalty"]} at full loyalty')]
    j, marks = japan[name], {1: "good", -1: "bad", 0: "normal"}
    return [("Power", j["power"]), ("Driver", f'{round(230 * j["power"])} yards'), ("Control", f'{j["control"]} (lower is straighter)'), ("Impact", j["impact"]), ("Spin", j["spin"]),
            ("Curve", j["curve"]), *((x.title(), marks[j[x]]) for x in ("rough", "sand", "rain", "approach"))]


ADVANCED = '<span class="x">, Advanced</span><span class="y"> Adv.</span>'   # in full, and for phones


def shorter(name):
    """A course's name, cut to one word on phones when it's a long one, to leave room for the player's name."""
    return re.sub(r"^(Mt\. )(Sakura)|^(Western|United|Northern|Kawana|Aloha)( \w+)", lambda m: f'<span class="x">{m[1]}</span>{m[2]}' if m[2] else f'{m[3]}<span class="x">{m[4]}</span>', boards.short(name))


def every_round():
    """[(kind, course, tee, mode, row)] for each round with a golfer we're sure of. Each player's best per board with that golfer. Kinds: 0 = the 12 main courses, 1 = Samurai, 2 = Big Cup, 3 = Mini Golf."""
    best = {}
    main = list(boards.COURSES)[:12]
    found = [(3 if r["course"] in boards.MINIGOLF else 0 if r["course"] in main else 1, r["course"], r["tee"], r["mode"], r) for r in boards.load()]
    found += [(2, course, next(t for t, name in boards.TEE_NAMES.items() if name == r["note"]), "", r) for course, some in boards.big_cups().items() for r in some]
    for kind, course, tee, mode, row in found:
        if row["character"] and row["sure"]:
            key = (kind, course, tee, mode, row["player"], row["character"])
            if key not in best or order(kind, row) < order(kind, best[key]):
                best[key] = row
    return [(*key[:4], row) for key, row in best.items()]


def order(kind, row):
    return -row["score"] if kind == 3 else row["score"], -int(row["points"] or 0), row["date"]


def rounds(name, scores):
    """The best rounds we know were played with this golfer. The other boards only fill the places the main courses leave."""
    mine = sorted((b for b in scores if b[4]["character"] == name), key=lambda b: (b[0], *order(b[0], b[4])))
    if not mine:
        return ""
    lines = []
    for kind, course, tee, mode, row in mine[:ROUNDS]:
        score = str(row["score"]) if kind == 3 else boards.minus(row["score"])
        page, title = ("mini-golf", course) if kind == 3 else (boards.COURSES[course][2], shorter(boards.COURSES[course][3]))
        if kind == 2:
            page, title = "big-cup", title + ", Big Cup"
        tee = boards.TEE_NAMES[tee].replace(" Tee", "") if tee else ""
        lines.append(f'<tr><td class="n s">{boards.linked(row, score, "../../../")}</td><td class="n t x">{row["points"]}</td><td class="p">{boards.named(row["player"], HAS_PAGE, "../../../leaderboards/")}</td>'
                     f'<td class="c"><a href="../../../leaderboards/{page}/">{title}</a></td><td class="z">{tee}{ADVANCED if mode else ""}</td>'
                     f'<td class="d x">{row["date"]}</td><td class="x">{boards.proof_of(row, "../../../")}</td></tr>')
    known = f"The best {ROUNDS} of {len(mine)} rounds" if len(mine) > ROUNDS else "The only round" if len(mine) == 1 else f"All {len(mine)} rounds"
    return (f"## Best Rounds\n\n{known} we know of with {name}, counting each player's best on each [board](../../leaderboards/index.md).\n\n"
            f'<div class="ranking golfer"><p class="bar"><strong>{name}</strong></p>\n<table><thead><tr><th class="s"><i>Score</i></th><th class="t x"><i>Points</i></th><th class="p"><i>Player</i></th><th><i>Course</i></th>'
            '<th><i>Tee</i></th><th class="x"><i>Date</i></th><th class="x"><i>Proof</i></th></tr></thead><tbody>\n' + "\n".join(lines) + "\n</tbody></table></div>\n")


def main():
    page = DOCS / "game/golfers.md"
    text = page.read_text(encoding="utf-8")
    head, *raw = rows("golfer-stats-(raw)")
    raw = {r[0]: dict(zip(head, r)) for r in raw}
    japan = {g["name"]: g for g in json.loads((ROOT / "data/version-golfers.json").read_text(encoding="utf-8"))["japan"]}
    voices = collections.defaultdict(list)
    for version, kind, character, actor, *_ in rows("voice-cast")[1:]:
        if kind == "golfer" and actor:
            voices[character].append((version, actor))
    windows = collections.defaultdict(dict)
    for name, _, lie, *frames in rows("impact-windows")[2:]:
        windows[name][lie] = frames
    prices = {r[2]: r[3] for r in rows("shop-prices")[1:]}
    found = boards.places(boards.load())
    global HAS_PAGE
    HAS_PAGE = set(found)
    scores = every_round()

    cards = {}
    for version, part in re.findall(r'=== "(North America|Japan)"\n(.*?)(?=\n=== |\n## )', text, re.S):
        for picture, name, rest in re.findall(r'<div class="card person">(<img [^>]*>)<p><strong>(?:<a [^>]*>)?([^<]+)(?:</a>)?</strong></p>(.*?)</div>', part):
            cards.setdefault(name, []).append((version, picture, rest))
    OUT.mkdir(exist_ok=True)
    for old in OUT.glob("*.md"):
        old.unlink()
    talkers = characters.main()
    for name, versions in cards.items():
        version, picture, rest = versions[0]
        letters = re.search(r'<p class="stats">.*?</p>', rest)[0]
        note = re.search(r'<p class="art">(.*?)</p>', rest)
        facts = [("Version", " and ".join(v for v, *_ in versions)), ("Other names", note[1] if note else ""), returning.row(returning.GOLFERS, name, "../../returning/")]
        facts += [(f"Voice, {v}" if len(voices[name]) > 1 else "Voice", a) for v, a in voices[name]]
        if prices.get(f"{name}'s costume"):
            price = prices[f"{name}'s costume"]
            facts.append(("Costume", f"{int(price):,} points in the shop" if price.isdigit() else price[:1].upper() + price[1:]))
        picture = picture.replace("../../assets", "../../../assets").replace(' loading="lazy"', "")
        parts = [f"---\nhide: [toc]\n---\n\n# {name}\n", f'<div class="course-top golfer-top"><div class="card person">{picture}{letters}</div>{table(facts)}</div>\n',
                 "[How to get each golfer](../../guides/unlock-conditions.md#golfers-and-costumes-vs-mode).\n" if version == "North America" else "",
                 f"[Everything {name} says](../character-dialogue.md#{name.lower()}).\n" if version == "North America" and name in talkers else "",
                 rounds(name, scores), f"## Exact Numbers\n\n{table(numbers(name, japan, raw))}\n"]
        if name in windows:
            parts.append("## Impact Window\n\nHow many frames the good part of the impact zone lasts, with the outer part in brackets. [How it works](../../guides/shot-system.md).\n\n"
                         f"| lie | {' | '.join(CLUBS)} | approach |\n|{' --- |' * (len(CLUBS) + 2)}\n" + "".join(f"| {lie} | {' | '.join(f)} |\n" for lie, f in windows[name].items()))
        parts.append("[All golfers](../golfers.md).\n")
        (OUT / f"{slug(name)}.md").write_text("\n".join(p for p in parts if p), encoding="utf-8")
    # Europe has other names for some golfers, so those cards go by the picture.
    pages = {slug(name) for name in cards}
    link = lambda m: slug(m[3]) if slug(m[3]) in pages else m[2]
    text = re.sub(r'(<div class="card person"><img [^>]*?golfers/\w\w-([\w-]+)\.webp[^>]*><p><strong>)(?:<a [^>]*>)?([^<]+)(?:</a>)?(</strong>)', lambda m: f'{m[1]}<a href="{link(m)}/">{m[3]}</a>{m[4]}', text)
    page.write_text(text, encoding="utf-8")
    print(len(cards), "golfers")
    caddies.main()


if __name__ == "__main__":
    main()
