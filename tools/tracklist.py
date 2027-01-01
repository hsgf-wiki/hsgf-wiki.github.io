"""Write the tracklist on docs/game/music.md from data/tracklist.csv.

Usage: python tools/tracklist.py
To link an upload, put its address in the video column, with &list= and the playlist. Then it opens in the playlist, and the page shows one player instead of 40. Lengths are one full playthrough, up to the point where the song repeats.
"""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def table(rows, headings):
    out = ["| # | " + " | ".join(headings) + " | Length |", "| --- |" + " --- |" * (len(headings) + 1)]
    for r in rows:
        length = f"[{r['length']}]({r['video']})" if r["video"] else r["length"]
        name = f"[{r['name']}](courses/{r['page']}.md)" if r["page"] else r["name"]
        if len(headings) == 1:
            detail = f" ({r['detail']})" if r["detail"] else ""
            out.append(f"| {r['number']} | {name}{detail} | {length} |")
        else:
            out.append(f"| {r['number']} | {name} | {r['detail']} | {length} |")
    return "\n".join(out)


PLAYLIST = "https://www.youtube.com/playlist?list=PLT2z8OsZsEF0"


def main():
    rows = list(csv.DictReader(open(ROOT / "data/tracklist.csv", encoding="utf-8")))
    kind = lambda k: [r for r in rows if r["kind"] == k]
    songs = kind("course") + kind("menu")
    done = sum(bool(r["video"]) for r in songs)
    more = "" if done == len(songs) else f" {done} of the {len(songs)} are up so far, and the rest are on their way."
    listen = "NawidNation uploaded every song to YouTube." if not more else "NawidNation is uploading every song to YouTube."
    text = f"""<!-- tracks -->
## Tracklist

The game has {len(kind('course')) + len(kind('menu'))} songs and {len(kind('jingle'))} jingles, all by Shingo Okumura. The names here just describe each one, because we haven't found song titles in the game. The length is one full playthrough. After that, the song repeats.

{listen} Click a length to play that song in the player. The next one starts by itself.{more}

<div class="tracks" markdown>

<div class="jukebox" markdown>

<{PLAYLIST}>

</div>

### Courses

{table(kind('course'), ['Course', 'Season'])}

### Menus and Modes

{table(kind('menu'), ['Song'])}

### Jingles

Most jingles play once.

{table(kind('jingle'), ['Jingle'])}

</div>
<!-- /tracks -->"""
    page = ROOT / "docs/game/music.md"
    old = page.read_text(encoding="utf-8")
    if "<!-- tracks -->" in old:
        new = re.sub(r"<!-- tracks -->.*?<!-- /tracks -->", lambda m: text, old, flags=re.S)
    else:
        new = old.replace("## Soundfonts\n", text + "\n\n## Soundfonts\n", 1)
    page.write_text(new, encoding="utf-8")


if __name__ == "__main__":
    main()
