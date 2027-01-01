"""Build the caddie dialogue page from data/caddie-lines.json.

lines[caddie][bank][set][voice number] is the line. Banks: cu = the ball goes
in, ns = normal, fs = trouble. The voice numbers are the game's own (table at
GAME.BIN 0x6911F0), and MOMENTS translates the developers' name for each.
The table there gives an entry in the voice bank, and the bank's own header says
which recording each entry plays. It isn't always the reverse of the file order.
"""
import csv
import html
import io
import json
import re
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data/caddie-lines.json"
CLIPS = DATA.with_name("caddie-clips.json")   # the recording of each line, in the same shape
VOICE = DATA.parents[1] / "docs/assets/voice/cu_amy1_00.mp3"   # without the recordings, the lines are plain text
CADDIES = ["Amy", "Bertha", "Kayla", "Greg", "Simon", "Sophie", "Kaz", "Clank", "Daxter"]
BANKS = {"cu": "In the hole", "ns": "Safe", "fs": "Trouble"}
SWING, AIR, FORE, GREEN, UNUSED = 40, 41, 42, 73, 75
# Voice number: (short name, developers' name, when it plays). Only the moments shown in the tables.
MOMENTS = {
    40: ("Right after the swing", "ﾅｲｽｼｮｯﾄ！ (Nice shot!)", "You hit it well (perfect or near-perfect impact) and it goes at least 80% of the club's distance. About 1 second in"),
    41: ("In the air", "いいですねー (Looking good)", "The ball will stop within 16.4 ft (5 m) of the pin, and the shot covers at least 100 yards and 80% of the club's distance. Even then it plays 70% of the time, about 2.5 seconds in"),
    73: ("On the green", "うまい (Nice one)", "You reached the green with at least two shots left for par, from over 33 yards (30 m), and the ball stops within 16.4 ft (5 m) of the pin. Even then it plays half the time"),
    42: ("Fore!", "ﾌｧｰ！ (Fore!)", "Instead of the line after the swing, when the ball first comes down out of bounds or within 10 ft (3 m) of it, at least 44 yards (40 m) away, or flies more than 40° off line. Never with the putter"),
    43: ("Oh!", "あっ！ (Oh!)", "The ball hits something, like the pin, swirls around the hole, or suddenly changes direction by more than 40°"),
    44: ("Big surprise", "おお〜 / うわ〜っ (Whoa!)", "Hitting the top of the flag"),
    54: ("Oh no!", "ああっ！！ (Oh no!)", "A mis-hit, or the ball goes into a bunker or hits certain things on the way"),
    55: ("Oh, good!", "おおーっ！ (Ooh!, lightly pleased)", "The ball goes into a bunker but gets back out on its own"),
    49: ("Go in!", "よし、入っちゃえ〜！ (Go on, get in!)", "A shot from off the green nears the hole"),
    56: ("Keep going", "そのまま〜 (Just like that)", "A putt of at least 23 ft (7 m) is about to reach the hole. Shorter ones from 9.8 ft (3 m) can get it too if they're for eagle or better"),
    50: ("As it drops", "えー！ (Whaaat!)", "A shot from off the green goes in for par or better"),
    52: ("No way", "うそ・・・ (No way...)", "The ball hits the pin or swirls around the hole, and one second later it still hasn't dropped"),
    57: ("So close", "惜しい〜 (So close)", "The caddie said the “Keep going” line and the putt missed, or a shot or putt from at least 9.8 ft (3 m) almost touches the hole and stops within 1.64 ft (50 cm)"),
    53: ("Aww", "あ〜あ (Aww)", "The ball rolls past the hole, or lands out of bounds or in the water, or a shot for eagle or better misses the green"),
    58: ("Yikes!", "きゃっ！ (Eek!)", "The ball nearly hits the caddie"),
    45: ("Nice approach", "Nice approach", "A short shot stops near the pin"),
    46: ("Nice on", "Nice on", "You reached the green in good time for par"),
    47: ("Nice out", "Nice out", "Out of a bunker and onto the green"),
    48: ("Amazing", "すご〜い！ (Amazing!)", "A shot from over 60 yards stops within 6.6 ft (2 m) of the pin"),
    51: ("Nice touch", "Nice touch", "A putt from over 33 ft (10 m) stops within 3.3 ft (1 m)"),
    59: ("Out of bounds", "OBです (It's OB)", "The shot went out of bounds"),
    62: ("In the water", "池で〜す (It's in the pond)", "The shot went in the water"),
    63: ("Unplayable", "Unplayable", "You can't play it from there"),
    60: ("Safe", "セーフです (It's safe)", "The ball first came down out of bounds or within 10 ft (3 m) of it, but stopped in play, still within 33 ft (10 m) of out of bounds"),
    61: ("Another ball", "もう１球お願いします (Another ball, please)", "You're about to hit again from the same spot as your last shot, like after going out of bounds"),
    66: ("Hole-in-one", "Hole in one!?", "Hole-in-one"),
    65: ("Double eagle", "うわ、入っちゃった！ (Wow, it went in!)", "Double eagle (albatross)"),
    67: ("Eagle", "Nice eagle", "Eagle"), 68: ("Birdie", "Nice birdie", "Birdie"), 69: ("Par", "Nice par", "Par"),
    70: ("Holed out", "Nice in", "Bogey, or holing out in a putting game"),
    74: ("Yes!", "やった (Yes!)", "The ball drops for an eagle or better"),
    64: ("New record", "記録更新です (It's a new record)", "You set a record"),
}
FLYING = {42, 43, 44, 54, 55, 49, 56, 58}

def moment(voice):
    return "Never played" if voice == UNUSED else MOMENTS[voice][0]


def key(line):
    return re.sub(r"[^a-z0-9 ]", "", line.lower()).strip()


class Line(str):
    clip = None


def load():
    """The lines, each with the name of its recording"""
    lines = json.loads(DATA.read_text(encoding="utf-8"))["lines"]
    clips = json.loads(CLIPS.read_text(encoding="utf-8"))
    for name, banks in lines.items():
        for bank, sets in banks.items():
            for i, group in enumerate(sets):
                for voice in group:
                    group[voice] = Line(group[voice])
                    group[voice].clip = clips[name][bank][i][voice]
    return lines


def quote(line):
    """A line as a button that plays it (docs/assets/voice.js)"""
    words = "“" + html.escape(line, quote=False) + "”"
    return f'<button type="button" class="say" data-clip="{line.clip}">{words}</button>' if VOICE.exists() else words


def unique(lines):
    out = {}
    for line in lines:
        out.setdefault(key(line), line)
    return list(out.values())


def badge(outcomes):
    order = [b for b in BANKS if b in outcomes]
    return " or ".join(f'<span class="out {b}">{BANKS[b].lower() if i else BANKS[b]}</span>' for i, b in enumerate(order))


def rows(banks, first):
    """Rows of (first line, air line, green line) -> the results they can mean. first is SWING or FORE."""
    paths, spelling = {}, {}
    for bank in BANKS:
        for lines in banks[bank]:
            # In trouble, only the first line can play: the other two need the ball to stop near the pin.
            path = [lines[str(first)], None, None] if bank == "fs" else [lines[str(v)] for v in (first, AIR, GREEN)]
            for line in path:
                if line:
                    spelling.setdefault(key(line), line)
            paths.setdefault(tuple(key(l) if l else "" for l in path), set()).add(bank)

    def meaning(prefix):
        return set().union(*(o for p, o in paths.items() if p[:len(prefix)] == prefix))

    def tells(prefix):
        # A line that safe shots never get. After a normal swing you can see for yourself if it's in trouble, but not after "Fore!".
        # Silence proves nothing, because any line can be skipped.
        return "cu" in meaning(prefix) and "ns" not in meaning(prefix) and (first == SWING or "fs" not in meaning(prefix))

    # Shots that end up in the hole first, keeping equal first lines together.
    rank = lambda prefix: sorted(list(BANKS).index(b) for b in meaning(prefix))
    ordered = sorted(paths, key=lambda p: [x for n in (1, 2, 3) for x in (rank(p[:n]), p[n - 1])])
    out = []
    for i, path in enumerate(ordered):
        cells = []
        for n in (1, 2, 3):
            prefix = path[:n]
            if i and ordered[i - 1][:n] == prefix:
                continue
            span = sum(p[:n] == prefix for p in ordered)
            # Marked only at the first line that gives it away.
            mark = path[n - 1] and tells(prefix) and (n == 1 or not tells(path[:n - 1]))
            line = quote(spelling[path[n - 1]]) if path[n - 1] else "–"
            cells.append(f"<td{f' rowspan={span}' if span > 1 else ''}{' class=tell' if mark else ''}>{line}</td>")
        out.append(f"<tr>{''.join(cells)}<td>{badge(paths[path])}</td></tr>")
    return "".join(out)


def tree(banks):
    return ('<div class="tree"><table><tr><th>Right after the swing</th><th>In the air</th><th>On the green</th><th>Where it ends up</th></tr>'
            + rows(banks, SWING) + '<tr><th colspan=4>When the caddie calls “Fore!” instead</th></tr>' + rows(banks, FORE) + "</table></div>")


def others(banks):
    def said(bank, voice):
        return unique(l[str(voice)] for l in banks[bank] if str(voice) in l)
    elsewhere = {key(l) for b in ("ns", "fs") for lines in banks[b] for v, l in lines.items() if int(v) != UNUSED}
    out = ["<table><tr><th>Moment</th>" + "".join(f"<th>{n}</th>" for n in BANKS.values()) + "</tr>"]
    for voice, (name, _, _) in MOMENTS.items():
        if voice in (SWING, AIR, FORE, GREEN):
            continue
        cells = []
        for bank in BANKS:
            lines = [f"<strong class=tell>{quote(l)}</strong>" if bank == "cu" and voice in FLYING and key(l) not in elsewhere else quote(l)
                     for l in said(bank, voice)]
            cells.append("<td>" + "<br>".join(lines) + "</td>")
        if any(c != "<td></td>" for c in cells):
            out.append(f"<tr><td>{name}</td>{''.join(cells)}</tr>")
    return "".join(out) + "</table>"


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
    lines = load()
    out = [INTRO.replace("- Read from left", "- Click a line to hear it.\n- Read from left") if VOICE.exists() else INTRO]
    for name in CADDIES:
        banks = lines[name]
        out.append(f"## {name}\n\n<img class=\"caddie\" src=\"../../assets/img/caddies/us-{name.lower()}.webp\" alt=\"{name}\" loading=\"lazy\">\n\n"
                   + tree(banks) + "\n")
        out.append(f"<details><summary>{name}'s other lines</summary>{others(banks)}</details>\n")
        link = f"https://www.youtube.com/watch?v={VIDEOS[name]}"
        out.append(f'<p><a href="{link}">{link}</a></p>\n')
    out.append("## Mochi\n\n<img class=\"caddie\" src=\"../../assets/img/caddies/us-mochi.webp\" alt=\"Mochi\" loading=\"lazy\">\n\n"
               "Mochi is a dog, and only barks, whines and growls. The recordings still come in the same three groups.\n")
    out.append("## When each line plays\n\n<table><tr><th>Moment</th><th>The developers' name</th><th>When</th></tr>"
               + "".join(f"<tr><td>{a}</td><td>{html.escape(b)}</td><td>{html.escape(c)}</td></tr>" for a, b, c in MOMENTS.values()) + "</table>\n")
    out.append("## Recorded but never played\n\nEvery caddie also has lines for a moment the developers called ダメですね (That's no good). "
               "Nothing in the final game's code plays them, so you won't hear these.\n\n<table><tr><th>Caddie</th><th>Lines</th></tr>"
               + "".join(f"<tr><td>{n}</td><td>{'<br>'.join(quote(l) for l in unique(l for b in lines[n].values() for s in b for l in [s[str(UNUSED)]]))}</td></tr>" for n in CADDIES)
               + "</table>\n")
    out.append(SOURCES)
    table = io.StringIO()
    write = csv.writer(table, lineterminator="\n")
    write.writerow(["caddie", "result", "set", "moment", "line"])
    for name in CADDIES:
        for bank, label in BANKS.items():
            for number, group in enumerate(lines[name][bank], 1):
                for voice, line in group.items():
                    write.writerow([name, label, number, moment(int(voice)), line])
    return "\n".join(out), table.getvalue()


INTRO = """# Caddie dialogue trees

When you hit the ball, the game has already worked out where it will stop. The caddie then picks lines from one of three groups: in the hole, safe or trouble. So some lines tell you the result early.

## How to read the tables

- Read from left to right. Each column has its own lines: a line for right after the swing is never said in the air or on the green.
- <strong class="tell">Bold on green</strong> means the ball is going in. In the tables, it marks the first line that gives it away, so it can depend on the lines before it. Under "other lines", it marks the ones only said when the ball goes in.
- Kayla's “I'm in a beauty pageant!”, Sophie's “I am so proud of you!” and Clank's “That got my circuits buzzing” are green too, but they can also start a trouble shot. Safe shots never get them, so if the ball isn't heading for trouble, it's going in.
- **In the hole** means it's going in. **Trouble** is out of bounds, water or anywhere else you can't play from. **Safe** is everything else.
- You won't always hear all three lines, because each has its own rules:
    - **Right after the swing:** a good swing that goes at least 80% of the club's distance.
    - **"Fore!" instead:** the ball first comes down out of bounds or within 10 ft of it, at least 44 yards away, or flies far off line. It looks bad, but a lucky bounce can still make it safe or even send it in.
    - **In the air:** the same 80%, and the shot must go **at least 100 yards** and stop within 16 ft of the pin. Even then it only plays 70% of the time.
    - **On the green:** the shot must go over 33 yards and stop within 16 ft of the pin, with at least two shots left for par. It plays half the time.
- So a trouble shot only gets the first line, and any line in the air means it isn't trouble, even after a "Fore!". That line doesn't always follow, though. On a shot under 100 yards, no line in the air tells you nothing.
- Bertha's “Ah Yahweh!” is a special one: it's a "Fore!" that she only says when the ball is going in. It can happen on Samurai's hole 1, when the ball lands close to out of bounds.
- Each group has three sets of lines, and the caddie goes through them in order: 1, 2, 3, then 1 again.
- Some shots give nothing away, because the same lines are recorded for more than one result.

Evking22 recorded every line of the nine caddies who talk. Each video is under that caddie's tables.

[Download every line as CSV](../downloads/caddie-lines.csv)
"""
SOURCES = """## How we know

- The moments, groups and conditions come from the North American game's code (GAME.BIN: voice table 0x6911F0, reactions 0x691590, group choice 0x5C9BE0). Each voice bank's header says which recording goes with which moment.
- NawidNation's double eagles with every caddie, in the video below, have the same recordings in the same order as the "in the hole" lines here, for all nine caddies who talk.
- NawidNation's out of bounds video, also below, has the "Fore!" lines in the place of the line after the swing, with the line in the air after most of the ones that came back.
- The moment names are the developers' own, translated from Japanese.
- The lines come from the North American voices. Speech recognition typed them out, then NawidNation listened to the recordings and corrected them. If you hear one differently, please tell us in #hsgf-archive.
- This is for normal golf. Minigolf has its own group of lines.

<p><a href="https://www.youtube.com/watch?v=nWqVnTn-CAU">https://www.youtube.com/watch?v=nWqVnTn-CAU</a></p>

<p><a href="https://www.youtube.com/watch?v=z-syxkMoXII">https://www.youtube.com/watch?v=z-syxkMoXII</a></p>
"""
