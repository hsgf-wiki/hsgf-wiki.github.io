"""Build docs/game/character-dialogue.md and its CSV from data/character-lines.csv: what the golfers, the caddies on the menu and the shopkeeper say.

Run by tools/golfers.py, which also links each golfer's page here.
"""
import csv
import html
import re
import shutil
from pathlib import Path

from select_grid import GOLFERS, grid

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data/character-lines.csv"
VOICE = ROOT / "docs/assets/voice"   # an mp3 of each line, named after its clip. Without this folder the lines are plain text.
HEAD = """# Character Dialogue

Everything the golfers say in the North American version, plus the shopkeeper and what the caddies say when you pick them. What the caddies say during a round is in the [Caddie Dialogue Trees](../guides/caddie-dialogue-trees.md).

To find a line, use the search at the top of the site, or [download every line as CSV](../downloads/character-lines.csv).

## When They Talk

- **Picked:** each golfer has one line for their normal outfit and one for their [shop costume](../guides/unlock-conditions.md#golfers-and-costumes-vs-mode). As a VS Mode opponent they have two others, one for Normal and one for Hard. Jak and Ratchet only have one outfit and no Hard version, so they have lines that never play. One of Jak's was for his [Jak II outfit](../guides/early-builds.md), which was cut.
- **VS Mode:** these are your opponent's lines. The ones about the score depend on how many holes they're ahead or behind, and the last ones on how the match ends.
- **Heckles:** these are for games with two or more players. With the [Hecklets](items.md) from the shop, you can press L2 or R2 to jeer at whoever is playing.
- **Good swings:** each golfer has two. One is for a well-timed 1W drive at full power, in the strongest power mode. The other is for a super backspin, super topspin, super sidespin or skull shot.
- **Swirls out:** the ball catches the edge of the cup, swirls or turns sharply, and stays out.
- **Ahead of your best score:** if your score during a round is already better than your best for that course, your golfer says one of two lines at the start of the next hole. Some golfers have the same line twice.
- **Z's hole results:** Z is the only golfer with other lines for these in his shop costume.
- **Finishes within 1.64 ft of the hole:** the line plays while the ball is still on its way, when it will end up in the hole or within 1.64 ft (0.5 m) of its middle. A putt has to start at least 32.8 ft (10 m) away. [More about this line](../guides/discoveries/near-hole-voice-line.md). North American Sam and Hubert have a line for this, but the game never plays it. [A code](../codes.md#sam-and-hubert-near-hole-lines) brings it back.
- **HSG CD/Voice:** the [CD from the shop](items.md) plays 76 lines for each golfer, including the ones that never play in a game. It only leaves out the lines for a bogey, par, birdie or eagle, and one of Falcon's that nothing in the game plays: “Still happy as a peppy!” Evking22 spotted that one.
- Lines under "other" are ones we can't place exactly.
- **(?)** marks a line we aren't sure about.
"""
END = """## How We Know

- NawidNation listened to every recording and corrected what speech recognition typed out. If you hear one differently, please [tell us](../contact.md).
- The moments come from the game's code and the names of its voice files. Bogey, par, birdie and eagle were matched by playing.
"""
ORDER = ["Menus", "On the course", "VS Mode", "Multiplayer"]


def load():
    with open(DATA, encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def quote(row):
    """A line as a button that plays it (docs/assets/voice.js). Sounds like *Yawn* are in italics."""
    line = row["line"]
    sure = line.replace(" (?)", "")
    words = "“" + re.sub(r"\*([A-Za-z]+)\*", r"<em>\1</em>", html.escape(sure, quote=False)) + "”"
    return (f'<button type="button" class="say" data-clip="{row["clip"]}">{words}</button>' if VOICE.exists() else words) + (" (?)" if sure != line else "")


def once(lines):
    """Without the same words twice in one list"""
    return list({x["line"]: x for x in reversed(lines)}.values())[::-1]


def table(lines):
    groups = {}
    for x in lines:
        groups.setdefault(x["moment"], []).append(x)
    return "<table><tr><th>Moment</th><th>Lines</th></tr>" + "".join(f"<tr><td>{m}</td><td>{'<br>'.join(map(quote, once(some)))}</td></tr>" for m, some in groups.items()) + "</table>"


def sort(lines):
    """Picked first, then in the order things happen"""
    first = ["Picked in the normal outfit", "Picked as a Normal opponent"]
    last = ["Other reactions", "Other hole results", "Award ceremony", "Other lines"]
    return sorted(lines, key=lambda x: (x["moment"].startswith("Never"), not x["moment"].startswith("Picked"), x["moment"] not in first, last.index(x["moment"]) if x["moment"] in last[:3] else -1, x["moment"].startswith(("Wins", "Loses")), x["moment"] == "Other lines"))


def main():
    lines = load()
    who = lambda role: list(dict.fromkeys(x["character"] for x in lines if x["role"] == role))
    out = [HEAD.replace("To find a line,", "Click a line to hear it. To find one,") if VOICE.exists() else HEAD, "## Golfers\n", grid(lambda name: f"#{name.lower()}") + "\n"]
    assert sorted(GOLFERS) == sorted(who("golfer"))
    for name in GOLFERS:
        mine = [x for x in lines if x["character"] == name and x["role"] == "golfer"]
        out.append(f'### {name}\n\n<img class="caddie" src="../../assets/img/golfers/us-{name.lower()}.webp" alt="{name}" loading="lazy">\n')
        out.append(table(sort([x for x in mine if x["where"] == "Menus"])) + "\n")
        for where in ORDER[1:]:
            some = sort([x for x in mine if x["where"] == where])
            title = {"Multiplayer": "heckles"}.get(where, where if where == "VS Mode" else where.lower())
            out.append(f"<details><summary>{name}: {title}</summary>{table(some) if where != "Multiplayer" else "<p>" + "<br>".join(map(quote, once(some))) + "</p>"}</details>\n")
    caddies = [x for x in lines if x["role"] == "caddie"]
    cells = "".join(f'<tr><td><a href="../caddies/{n.lower()}/">{n}</a></td><td>{"<br>".join(quote(x) for x in caddies if x["character"] == n)}</td></tr>' for n in sorted(who("caddie")))
    out.append(f"## Caddies on the Menu\n\nWhat they say when you pick them.\n\n<table><tr><th>Caddie</th><th>Lines</th></tr>{cells}</table>\n")
    out.append("## Shop\n\nStacey runs the shop.\n\n" + "<br>\n".join(quote(x) for x in lines if x["role"] == "shop") + "\n")
    out.append(END)
    (ROOT / "docs/game/character-dialogue.md").write_text("\n".join(out), encoding="utf-8")
    shutil.copyfile(DATA, ROOT / "docs/downloads/character-lines.csv")
    missing = [x["clip"] for x in lines if VOICE.exists() and not (VOICE / f"{x['clip']}.mp3").exists()]
    assert not missing, missing
    print(len(lines), "character lines")
    return {n for n in who("golfer")}


if __name__ == "__main__":
    main()
