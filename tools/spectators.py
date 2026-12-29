"""Write docs/game/spectators.md from data/spectators.json: everyone in the crowd, and the courses they show up on.

Usage: python tools/spectators.py
The data was read from the crowd files on the North American disc.
"""
import json
from pathlib import Path

from animals import COURSES, SLUGS

ROOT = Path(__file__).resolve().parent.parent
PHOTOGRAPHERS = ("015", "016")


def where(courses):
    if courses == list(range(1, 13)):
        return "Every course except Samurai and mini golf"
    return ", ".join(f'<a href="../courses/{SLUGS[c - 1]}/">{COURSES[c - 1]}</a>' for c in courses)


def main():
    data = json.loads((ROOT / "data/spectators.json").read_text())
    kids = ("023", "024", "025", "026", "214", "229", "230", "231")
    staff = [n for n in data if n.startswith("4")]
    groups = [("Photographers", PHOTOGRAPHERS), ("Matching Outfits", staff), ("Kids", kids),
              ("Everyone Else", [n for n in data if n not in (*PHOTOGRAPHERS, *staff, *kids)])]
    text = {"Matching Outfits": "These four wear green and yellow, so they may be staff. They have a file of their own on each of those 12 courses, apart from the rest of the crowd."}
    out = []
    for title, people in groups:
        cards = "\n".join(f'<div class="card"><img src="../../assets/img/spectators/{n}.webp" alt="Spectator {n}" width="160" height="320" loading="lazy">'
                          f"<p><strong>{n}</strong></p><p>{where(data[n])}</p></div>" for n in people)
        out.append(f"## {title}\n\n" + (text[title] + "\n\n" if title in text else "") + f'<div class="crowd">{cards}</div>\n')
    page = f"""# Spectators

There are {len(data)} different people in the crowd. The game calls the crowd the gallery. It shows up in tournaments, and you can turn it off in Options.

They don't have names, so this page uses the numbers from the game's files. Each crowd file holds 10 people, picked from the ones listed for that course, so you won't see everybody at once.

If the game freezes on Now Loading in PCSX2 with the gallery on, use the [gallery freeze fix](../codes.md#gallery-freeze-fix).

<div class="pictures"><figure><img src="../../assets/img/spectators/poses.webp" alt="Spectator 204 standing, clapping, with a hand over the face and seen from behind" loading="lazy"><figcaption>Spectator 204 standing, clapping, covering up, and from behind. Everyone in the crowd is a flat picture.</figcaption></figure></div>

{chr(10).join(out)}
<p class="art">Art from the game, © 2004 Sony Computer Entertainment / Clap Hanz.</p>
"""
    (ROOT / "docs/game/spectators.md").write_text(page, encoding="utf-8")
    print(len(data), "spectators")


if __name__ == "__main__":
    main()
