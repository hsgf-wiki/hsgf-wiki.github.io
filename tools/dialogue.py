"""Build the caddie dialogue page from data/caddie-lines.json.

lines[caddie][bank][set][voice number] is the line. Banks: cu = the ball goes
in, ns = normal, fs = trouble. The voice numbers are the game's own (table at
GAME.BIN 0x6911F0), and MOMENTS translates the developers' name for each.
"""
import csv
import html
import io
import json
import re
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data/caddie-lines.json"
CADDIES = ["Amy", "Bertha", "Kayla", "Greg", "Simon", "Sophie", "Kaz", "Clank", "Daxter"]
BANKS = {"cu": "In the hole", "ns": "Safe", "fs": "Trouble"}
SWING, AIR, GREEN, UNUSED = 40, 41, 73, 75
# Voice number: (short name, developers' name, when it plays). Only the moments shown in the tables.
MOMENTS = {
    40: ("Right after the swing", "ﾅｲｽｼｮｯﾄ！ (Nice shot!)", "You hit it well (perfect or near-perfect impact), about 1 second in"),
    41: ("In the air", "いいですねー (Looking good)", "The ball will stop within 16.4 ft (5 m) of the pin, and the shot covers at least 100 yards and 80% of the club's distance. Even then it plays 70% of the time, about 2.5 seconds in"),
    73: ("On the green", "うまい (Nice one)", "You reached the green with two shots left for par, close to the pin. Plays about half the time"),
    42: ("Fore!", "ﾌｧｰ！ (Fore!)", "Likely when the ball heads for people"),
    43: ("Oh!", "あっ！ (Oh!)", "Likely when something sudden happens, such as a bad bounce"),
    44: ("Big surprise", "おお〜 / うわ〜っ (Whoa!)", "Hitting the flag, and likely spinning around the cup"),
    54: ("Oh no!", "ああっ！！ (Oh no!)", "A mis-hit, and likely when it heads for trouble"),
    55: ("Oh, good!", "おおーっ！ (Ooh!, lightly pleased)", "Likely when a bad-looking shot comes good"),
    49: ("Go in!", "よし、入っちゃえ〜！ (Go on, get in!)", "A shot from off the green nears the hole"),
    56: ("Keep going", "そのまま〜 (Just like that)", "A putt is rolling at the hole"),
    50: ("As it drops", "えー！ (Whaaat!)", "A shot from off the green goes in for par or better"),
    52: ("No way", "うそ・・・ (No way...)", "Likely when it looked in, but wasn't"),
    57: ("So close", "惜しい〜 (So close)", "Likely a near miss"),
    53: ("Aww", "あ〜あ (Aww)", "A missed putt, or the ball stops in a bunker"),
    58: ("Yikes!", "きゃっ！ (Eek!)", "The ball nearly hits the caddie"),
    45: ("Nice approach", "Nice approach", "A short shot stops near the pin"),
    46: ("Nice on", "Nice on", "You reached the green in good time for par"),
    47: ("Nice out", "Nice out", "Out of a bunker and onto the green"),
    48: ("Amazing", "すご〜い！ (Amazing!)", "A shot from over 60 yards stops within 6.6 ft (2 m) of the pin"),
    51: ("Nice touch", "Nice touch", "A putt from over 33 ft (10 m) stops within 3.3 ft (1 m)"),
    59: ("Out of bounds", "OBです (It's OB)", "The shot went out of bounds"),
    62: ("In the water", "池で〜す (It's in the pond)", "The shot went in the water"),
    63: ("Unplayable", "Unplayable", "You can't play it from there"),
    60: ("Safe", "セーフです (It's safe)", "Likely when it nearly went out of bounds"),
    61: ("Another ball", "もう１球お願いします (Another ball, please)", "Likely before a replacement ball"),
    66: ("Hole-in-one", "Hole in one!?", "Hole-in-one"),
    65: ("Wow, it's in", "うわ、入っちゃった！ (Wow, it went in!)", "Likely an albatross"),
    67: ("Eagle", "Nice eagle", "Eagle"), 68: ("Birdie", "Nice birdie", "Birdie"), 69: ("Par", "Nice par", "Par"),
    70: ("Holed out", "Nice in", "Bogey, or holing out in a putting game"),
    74: ("Yes!", "やった (Yes!)", "Celebrating, likely an eagle or better"),
    64: ("New record", "記録更新です (It's a new record)", "You set a record"),
}
FLYING = {42, 43, 44, 54, 55, 49, 56, 58}

# From play (the owner, 2026-12-30). Slot 75 has no caller that we found, but these lines from it are heard after the swing,
# and the NOT_HEARD ones never are, though slot 40 has them in one or two sets.
HEARD = {("Amy", "Nice shot!"), ("Bertha", "Tofu Freak!"), ("Kayla", "Yummy hamburger!"), ("Kayla", "I'm in a beauty pageant!"), ("Kayla", "Good one, Captain!"),
         ("Kayla", "All thanks to me!"), ("Sophie", "I am so proud of you!"), ("Sophie", "There's nothing you can't do")}
NOT_HEARD = {("Sophie", "Stop staring and start playing!"), ("Amy", "You have poorly connected freckles")}


def swings(name, lines):
    """The lines a set can say right after the swing."""
    return [l for l in [lines[str(SWING)]] if (name, l) not in NOT_HEARD] + [l for l in [lines.get(str(UNUSED))] if (name, l) in HEARD] or [None]


def moment(name, voice, line):
    if voice == SWING and (name, line) in NOT_HEARD or voice == UNUSED and (name, line) not in HEARD:
        return "Never played"
    return MOMENTS[SWING if voice == UNUSED else voice][0]


def key(line):
    return re.sub(r"[^a-z0-9 ]", "", line.lower()).strip()


def quote(line):
    return "“" + html.escape(line, quote=False) + "”"


def unique(lines):
    out = {}
    for line in lines:
        out.setdefault(key(line), line)
    return list(out.values())


def badge(outcomes):
    order = [b for b in BANKS if b in outcomes]
    return " or ".join(f'<span class="out {b}">{BANKS[b].lower() if i else BANKS[b]}</span>' for i, b in enumerate(order))


def tree(name, banks):
    """Rows of (swing line, air line, green line or None) -> the results they can mean."""
    paths, spelling = {}, {}
    for bank in BANKS:
        for lines in banks[bank]:
            for swing in swings(name, lines):
                # In trouble, only the swing line can play: the other two need the ball to stop near the pin.
                path = [swing, None, None] if bank == "fs" else [swing, lines[str(AIR)], lines[str(GREEN)]]
                for line in path:
                    if line:
                        spelling.setdefault(key(line), line)
                paths.setdefault(tuple(key(l) if l else "" for l in path), set()).add(bank)
    # Shots that end up in the hole first, keeping equal first lines together.
    def meaning(prefix):
        return set().union(*(o for p, o in paths.items() if p[:len(prefix)] == prefix))
    rank = lambda prefix: sorted(list(BANKS).index(b) for b in meaning(prefix))
    ordered = sorted(paths, key=lambda p: [x for n in (1, 2, 3) for x in (rank(p[:n]), p[n - 1])])
    out = ['<div class="tree"><table><tr><th>Right after the swing</th><th>In the air</th><th>On the green</th><th>Where it ends up</th></tr>']
    for i, path in enumerate(ordered):
        cells = []
        for n in (1, 2, 3):
            prefix = path[:n]
            if i and ordered[i - 1][:n] == prefix:
                continue
            span = sum(p[:n] == prefix for p in ordered)
            tells = len(meaning(prefix)) == 1 and (n == 1 or len(meaning(path[:n - 1])) > 1)
            tells = tells and path[n - 1]  # silence proves nothing, because any line can be skipped
            line = quote(spelling[path[n - 1]]) if path[n - 1] else "–"
            cells.append(f"<td{f' rowspan={span}' if span > 1 else ''}{' class=tell' if tells else ''}>{line}</td>")
        out.append(f"<tr>{''.join(cells)}<td>{badge(paths[path])}</td></tr>")
    return "".join(out) + "</table></div>"


def others(banks):
    def said(bank, voice):
        return unique(l[str(voice)] for l in banks[bank] if str(voice) in l)
    elsewhere = {key(l) for b in ("ns", "fs") for lines in banks[b] for v, l in lines.items() if int(v) != UNUSED}
    out = ["<table><tr><th>Moment</th>" + "".join(f"<th>{n}</th>" for n in BANKS.values()) + "</tr>"]
    for voice, (name, _, _) in MOMENTS.items():
        if voice in (SWING, AIR, GREEN):
            continue
        cells = []
        for bank in BANKS:
            lines = [f"<strong>{quote(l)}</strong>" if bank == "cu" and voice in FLYING and key(l) not in elsewhere else quote(l)
                     for l in said(bank, voice)]
            cells.append("<td>" + "<br>".join(lines) + "</td>")
        if any(c != "<td></td>" for c in cells):
            out.append(f"<tr><td>{name}</td>{''.join(cells)}</tr>")
    return "".join(out) + "</table>"


def mixed_up(name, banks):
    """Lines that can be the swing line or the air line, so when you hear them matters."""
    first = {key(l): l for b in banks.values() for s in b for l in swings(name, s) if l}
    second = {key(s[str(AIR)]) for b, sets in banks.items() for s in sets if b != "fs"}
    return [first[k] for k in first if k in second]


# Evking22's video of each caddie's lines. tools/videos.py turns the links into players.
VIDEOS = {
    "Amy": "yGBjt_foYbA",
    "Bertha": "I_YZ9v_DyIk",
    "Kayla": "SoQ20VQLYQ8",
    "Greg": "CRbPegTjWNE",
    "Simon": "GTgdCN7mrgY",
    "Sophie": "SrzuuwhtaEM",
    "Kaz": "hVcrJc28tZg",
    "Clank": "XnE7Eebh5LY",
    "Daxter": "aG2pwCMezkc",
}


def page():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    lines = data["lines"]
    out = [INTRO]
    for name in CADDIES:
        banks = lines[name]
        out.append(f"## {name}\n\n<img class=\"caddie\" src=\"../../assets/img/caddies/us-{name.lower()}.webp\" alt=\"{name}\" loading=\"lazy\">\n\n"
                   + tree(name, banks) + "\n")
        both = mixed_up(name, banks)
        if both:
            out.append(f"<p>{name} can say {' and '.join(map(quote, both))} right after the swing or in the air, so go by when you hear it.</p>\n")
        out.append(f"<details><summary>{name}'s other lines</summary>{others(banks)}</details>\n")
        link = f"https://www.youtube.com/watch?v={VIDEOS[name]}"
        out.append(f'<p><a href="{link}">{link}</a></p>\n')
    out.append("## Mochi\n\n<img class=\"caddie\" src=\"../../assets/img/caddies/us-mochi.webp\" alt=\"Mochi\" loading=\"lazy\">\n\n"
               "Mochi is a dog, and only barks, whines and growls. The recordings still come in the same three groups.\n")
    out.append("## When each line plays\n\n<table><tr><th>Moment</th><th>The developers' name</th><th>When</th></tr>"
               + "".join(f"<tr><td>{a}</td><td>{html.escape(b)}</td><td>{html.escape(c)}</td></tr>" for a, b, c in MOMENTS.values()) + "</table>\n")
    out.append("## Recorded but never played\n\nEvery caddie also has lines for a moment the developers called ダメですね (That's no good). "
               "We found nothing in the final game's code that plays them. A few are still heard right after the swing, so those are in the tables above. These are the rest.\n\n<table><tr><th>Caddie</th><th>Lines</th></tr>"
               + "".join(f"<tr><td>{n}</td><td>{'<br>'.join(quote(l) for l in unique(l for b in lines[n].values() for s in b for l in [s[str(UNUSED)]] if (n, l) not in HEARD))}</td></tr>" for n in CADDIES)
               + "</table>\n")
    out.append(SOURCES)
    table = io.StringIO()
    write = csv.writer(table, lineterminator="\n")
    write.writerow(["caddie", "result", "set", "moment", "line"])
    for name in CADDIES:
        for bank, label in BANKS.items():
            for number, group in enumerate(lines[name][bank], 1):
                for voice, line in group.items():
                    write.writerow([name, label, number, moment(name, int(voice), line), line])
    return "\n".join(out), table.getvalue()


INTRO = """# Caddie dialogue trees

When you hit the ball, the game has already worked out where it will stop. The caddie then picks lines from one of three groups: in the hole, safe or trouble. So some lines tell you the result early.

## How to read the tables

- Read from left to right. The **green** line is the one that settles it.
- **In the hole** means it's going in. **Trouble** is out of bounds, water or anywhere else you can't play from. **Safe** is everything else.
- Any line can be skipped. You only hear the first after a good swing, and the second on a long shot that will stop within about 16 ft of the pin. So a trouble shot only gets the first one, and any line in the air means it isn't trouble.
- Each group has three sets of lines, and the caddie goes through them in order: 1, 2, 3, then 1 again.
- In the other lines, **bold** ones are only said when the ball is going in.

Evking22 recorded every line of the nine caddies who talk. Each video is under that caddie's tables.

[Download every line as CSV](../downloads/caddie-lines.csv)
"""
SOURCES = """## How we know

- The moments, groups and conditions come from the North American game's code (GAME.BIN: voice table 0x6911F0, reactions 0x691590, group choice 0x5C9BE0).
- The moment names are the developers' own, translated from Japanese.
- The lines come from the North American voices. Speech recognition typed them out, two models and up to five tries were compared, and what the line is for settled some of the rest. (?) marks the ones that are still a guess. If you can make one out, please tell us in #hsgf-archive.
- This is for normal golf. Minigolf has its own group of lines.
"""
