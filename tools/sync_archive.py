"""Regenerate the wiki pages from a posted HSGF archive folder.

Usage: python3 tools/sync_archive.py "<archive folder>"

Only files and codes listed here are published. An unlisted code stops the
sync, so a private test code cannot reach the site by accident.
credits.md and archive.md are hand-written. archive.md is only checked against the README's folders. In index.md, only the text between
the "latest" markers changes, and in game/items.md only what follows the "tables" marker.
"""
import csv
import re
import sys
from pathlib import Path

import corrections
import dialogue
import discoveries
import gallery
import merge
import pictures
import sections
import text_page
from text_page import convert
from titles import headings, title_case

DOCS = Path(__file__).resolve().parent.parent / "docs"

ABOUT = {
    "shot system": "The swing meter, impact, spin, ball flight and putting",
    "discoveries": "Secrets and mechanics found in the game's code",
    "wind guide": "How windy each course gets, by season",
    "unlock conditions": "How to get every golfer, course, costume and item",
    "hsg rank": "Titles, XP and how to become HSG Man",
    "passwords": "All 102 passwords and how they work",
    "tournament prizes": "All 38 prizes by rank, and the Stage Trials",
    "caddie dialogue trees": "What each caddie says after a shot, and which lines give the result away",
    "save file format": "What's stored in a save, byte by byte",
    "unused content": "Objects, models and audio the game never uses",
    "version differences": "Japan, North America, Europe and Korea compared",
    "beta differences": "Everything that changed after the public beta",
    "early builds": "A May 2004 alpha and two later betas",
    "timeline": "Release dates, disc dates and online play",
    "records": "The best scores and rarest shots",
    "critic reviews": "Scores and summaries of 59 reviews",
    "videos": "Commercials, trailers and promo videos",
    "legacy": "Guest characters, real golf links and sales",
    "credits": "Who made the game, and the voice cast",
    "box art": "Covers from every region and the magazine ad",
    "mng4 national tournament passwords": "Made passwords for the Japanese version",
}
GUIDES = """shot system|discoveries|wind guide|unlock conditions|hsg rank|passwords
tournament prizes|caddie dialogue trees|save file format|unused content
version differences|beta differences|early builds""".replace("\n", "|").split("|")
# Hand-written pages (guides/getting-started.md, history/making-of.md, history/what-players-said.md, leaderboards/ from tools/leaderboard.py, history/national-tournaments.md, and game/items.md from tools/items.py) aren't in the archive.
FIRST = {"guides": "- [Getting Started](getting-started.md): The controls, your first swing and every game mode\n",
         "history": "- [Making Of](making-of.md): How the voices and the American version were made\n"
                    "- [What Players Said](what-players-said.md): Forum posts about the beta, online play and Japan's tournaments\n"
                    "- [National Tournaments](national-tournaments.md): All 135 official and unofficial ones, with their rules\n"}
TABLES = """golfer names|caddie names|golfer stats|golfer stats (raw)|club and ball stats
impact windows|hole info|shop prices|vs xp table|passwords
mng4 national tournament passwords|beta number changes""".replace("\n", "|").split("|")
HISTORY_TABLES = "score records|voice cast|box art|credits".split("|")
HISTORY = "timeline|records|critic reviews|videos|legacy|credits|box art".split("|")
CODES = {
    "SCUS-97401_D7F42600.pnach": ("USA version", [
        "Sam and Hubert near-hole lines",
        "Hardware renderer dark bar fix",
        r"Fun\Gimme some sugar! - caddies only",
        r"Uncap\Wind up to 255",
        r"Uncap\Chip-in bonus over 300 points",
        r"Uncap\Minigolf points - no 50 or 5 limit",
        "Gallery freeze fix",
        r"Fun\Copy victory poses in replays",
    ]),
    "SCUS-97401_235155D7.pnach": ("May 2004 alpha", ["Unlock All Menus"]),
}
# Records found since the last archive: (heading in records.txt, video, HTML text). They go first in the list under it.
VERSION = re.compile(r"^(\d+\.\d+)\s+([A-Z][a-z]{2} \d{1,2}, \d{4})\s+(\S.*)$")


def read(path):
    text = path.read_text(encoding="utf-8-sig").replace("\r\n", "\n")
    if path.name == "wind guide.txt":   # the wiki leaves the averages out
        text = re.sub(r"(\d-\d) \(\d\.\d\)", r"\1", text).replace("The number in brackets is the average.\n\n", "")
    return re.sub(r"\b([Tt])he\s+project\s+owner\b", lambda m: ("A" if m[1] == "T" else "a") + " project co-owner", text)


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def title(name):
    name = name.replace("mng4", "Minna no Golf 4")
    return title_case(name)


def item(name, prefix="", kind=""):
    about = ABOUT.get(name) if not kind else None
    return f"- [{title(name)}{kind}]({prefix}{slug(name)}.md)" + (f": {about}" if about else "")


def add_text(pages, path, heading, text, **options):
    root = "../" * path.count("/") + "../"
    pages[path] = f"# {heading}\n\n" + convert(text, **options).replace(text_page.ROOT, root)


def cell(value):
    value = value.replace("|", "\\|").replace("\n", " ").replace("*", "\\*").replace("<", "&lt;")
    return re.sub(r"https?://(?:www\.)?([^/\s]+)\S*", lambda m: f"[{m[1]}]({m[0]})", value)


def add_table(pages, path, heading, source):
    raw = source.read_text(encoding="utf-8-sig")
    rows = [r for r in csv.reader(raw.splitlines()) if r]
    width = max(map(len, rows))
    rows = [[cell(c) for c in r] + [""] * (width - len(r)) for r in rows]
    download = f"downloads/{source.name.replace(' ', '-')}"
    pages[download] = raw
    rows.insert(1, ["---"] * width)
    pages[path] = (f"---\nhide: [toc]\n---\n\n# {heading}\n\n[Download as CSV](../{download})\n\n"
                   + "\n".join("| " + " | ".join(r) + " |" for r in rows) + "\n")


def add_records(page):
    # The scores, minigolf and Advanced Mode are on the Leaderboards page. Records only has the highlights: change records.txt and this file together.
    scores = (Path(__file__).parents[1] / "data/other-scores.md").read_text(encoding="utf-8")
    page, count = re.subn(r"(?is)## Best Scores\n.*?(?=## Longest Drive\n)", lambda m: scores, page)
    if count != 1:
        raise SystemExit("records.txt: can't find the scores")
    table = (Path(__file__).parents[1] / "data/longest-double-eagles.md").read_text(encoding="utf-8")
    page, count = re.subn(r"(?is)## Longest Double Eagles\n.*?(?=## Rare Shots\n)", lambda m: table, page)
    if count != 1:
        raise SystemExit("records.txt: can't find the double eagles")
    return page


def fence(text):
    if "~~~~" in text:
        raise SystemExit("text contains the fence marker")
    return "~~~~text\n" + text.strip("\n") + "\n~~~~\n"


def history(readme):
    body = readme.split("VERSION HISTORY\n", 1)[1].split("\n", 1)[1]
    entries = []
    for line in body.splitlines():
        match = VERSION.match(line)
        if match:
            entries.append([match[1], match[2], [match[3]]])
        elif line.startswith(" ") and line.strip() and entries:
            entries[-1][2].append(line.strip())
        elif line.strip():
            raise SystemExit(f"unexpected VERSION HISTORY line: {line!r}")
    header = re.search(r"^Version (\S+) - (.+)$", readme, re.M)
    if not entries or not header or list(header.groups()) != entries[-1][:2]:
        raise SystemExit("README header and newest VERSION HISTORY entry disagree")
    return entries[::-1]


def codes(path, approved):
    sections, name = {}, None
    text = read(path).replace('"Give me some sugar!"', '"Gimme some sugar!"').replace("GIVE ME SOME", "GIMME SOME").replace("Give me some sugar", "Gimme some sugar!")  # Bertha's real line
    for line in text.splitlines():
        match = re.match(r"^\[(.+)\]\s*$", line)
        if match:
            previous = sections.get(name, [])
            name = match[1]
            if name in sections:
                raise SystemExit(f"duplicate code: {name}")
            # Notes written just above a code belong to it, not to the code before.
            notes = []
            while previous and (not previous[-1].strip() or previous[-1].startswith("//")):
                notes.insert(0, previous.pop())
            sections[name] = [n for n in notes if n.strip()]
        elif name:
            sections[name].append(line)
    if set(sections) != set(approved):
        raise SystemExit(f"{path.name}: codes differ from the approved list: "
                         f"{sorted(set(sections) ^ set(approved))}")
    return sections


def main():
    archive = Path(sys.argv[1])
    pages = {}
    entries = history(read(archive / "README.txt"))
    out = ["# Changelog\n", "Copied from the archive README's version history.\n"]
    for number, date, text in entries:
        out.append(f"## {number} ({date})\n\n{' '.join(text)}\n")
    pages["changelog.md"] = "\n".join(out)

    out = ["# PCSX2 codes\n",
           "Download the cheat file for your game, or copy single codes below.\n",
           "## How to use them\n",
           "1. Put the file in PCSX2's `cheats` folder. Keep the file name.\n"
           "2. If you already have a file with that name, don't replace it. Paste the codes you want at the end of it.\n"
           "3. In PCSX2, right-click the game, then choose **Properties > Cheats**. Turn on **Enable Cheats** and tick the codes.\n"
           "4. Restart the game. Don't load an old save state.\n",
           (Path(__file__).parents[1] / "data/pcsx2-menus.md").read_text(encoding="utf-8")]
    for filename, (game, approved) in CODES.items():
        source = archive / "13-info" / filename
        found = codes(source, approved)
        head = re.search(r"^gametitle=.*$", read(source), re.M)
        pages[f"downloads/{filename}"] = "\n\n".join(
            ([head[0]] if head else [])
            + ["\n".join([f"[{n}]"] + [l for l in ls if l.strip()]) for n, ls in found.items()]) + "\n"
        out.append(f"## {game}\n\n[Download {filename}](downloads/{filename}){{ .md-button .md-button--primary download }}\n")
        for name, lines in found.items():
            about = [l.split("=", 1)[1] for l in lines if l.startswith("description=")]
            out.append(f"### {name.split(chr(92))[-1]}\n\n{' '.join(about)}\n")
            out.append(fence("\n".join([f"[{name}]"] + lines)))
        if filename == "SCUS-97401_D7F42600.pnach":  # from archive 1.3, kept on the wiki only
            out.append(read(DOCS.parent / "data/perfect-ai-v17.md"))
    pages["codes.md"] = "\n".join(out)

    links = {}
    for folder, names, ext in (("guides", GUIDES, "txt"), ("history", HISTORY, "txt"), ("tables", TABLES + HISTORY_TABLES, "csv")):
        links.update({f"{n}.{ext}": f"{folder}/{slug(n)}/" for n in names})
    links.update({f"{n}.csv": merge.address(n) for n in merge.HOMES})
    text_page.LINKS.update(links)

    for folder, source, names in (("guides", "13-info", GUIDES), ("history", "15-history", HISTORY)):
        for name in names:
            if name != "caddie dialogue trees":  # rebuilt as tables by dialogue.py
                add_text(pages, f"{folder}/{slug(name)}.md", title(name), read(archive / source / f"{name}.txt"))
        pages[f"{folder}/index.md"] = f"# {folder.title()}\n\n" + FIRST.get(folder, "") + "\n".join(map(item, names)).replace("(discoveries.md)", "(discoveries/index.md)") + "\n"

    for name in TABLES + HISTORY_TABLES:
        source = "15-history" if name in HISTORY_TABLES else "13-info"
        add_table(pages, f"tables/{slug(name)}.md", title(name), archive / source / f"{name}.csv")
    hole_info = "tables/hole-info.md", "downloads/hole-info.csv"
    pages.update(zip(hole_info, pictures.add_ground(*(pages[p] for p in hole_info))))
    pages["tables/index.md"] = ("# Tables\n\nClick a column heading to sort. Type in the box above a table to search it.\n\n"
                                + "\n".join(item(n) for n in TABLES + HISTORY_TABLES if n not in merge.HOMES) + "\n")

    info = archive / "13-info"
    pages["guides/caddie-dialogue-trees.md"], pages["downloads/caddie-lines.csv"] = dialogue.page()
    pages.update(pictures.courses(info / "hole info.csv", read(info / "wind guide.txt")))
    pages["game/golfers.md"] = pictures.golfers(info / "golfer stats.csv")
    pages["game/caddies.md"] = pictures.caddies(info / "caddie names.csv", read(info / "discoveries.txt"))
    pages["game/index.md"] = pictures.index()
    pages["history/records.md"] = add_records(pages["history/records.md"])
    beta = pages["guides/beta-differences.md"]
    pages["guides/beta-differences.md"] = beta.replace("\n## ", "\nSee [What Players Said](../history/what-players-said.md#the-public-beta-july-2004) for what testers thought of it.\n\n## ", 1)
    pictures.add_figures(pages)
    gallery.apply(pages)
    pages.update(discoveries.pages(read(info / "discoveries.txt"), pages.pop("guides/discoveries.md")))

    merge.apply(pages)

    mods = archive / "14-mods"
    add_text(pages, "mods/how-to-install-mods.md", "How to install mods", read(mods / "how to install mods.txt"))
    pages["mods/index.md"] = ("# Mods\n\n"
        "- [How to Install Mods](how-to-install-mods.md): Play as Sly Cooper in place of Hubert\n"
        "- [Minna no Golf 4 English Patch](mng4-english-patch.md): The Japanese version in English\n")
    add_text(pages, "mods/mng4-english-patch.md", "Minna no Golf 4 English patch",
             read(mods / "Minna no Golf 4 English patch (beta)" / "README.txt"))
    readme = read(archive / "README.txt").split("VERSION HISTORY\n", 1)[0]
    pages["archive.md"] = (DOCS / "archive.md").read_text(encoding="utf-8")   # hand-written, but it must cover every folder
    if entries[0][0] not in pages["archive.md"]:
        raise SystemExit(f"docs/archive.md: update it for {entries[0][0]}")
    for folder in sorted(set(re.findall(r"^\s*(\d\d-[a-z0-9-]+|xb-tools)\b", readme, re.M))):
        if f"`{folder}`" not in pages["archive.md"]:
            raise SystemExit(f"docs/archive.md: {folder} is missing")

    home = DOCS / "index.md"
    text, count = re.subn(r"(<!-- latest -->).*?(<!-- /latest -->)",
                          rf"\g<1>[Archive {entries[0][0]}, {entries[0][1]}](changelog.md)\g<2>", home.read_text(), flags=re.S)
    # Without the markers, the NEW line announces something else. Put them back there to announce the archive again.
    if count > 1:
        raise SystemExit("docs/index.md has more than one <!-- latest --> marker pair")
    pages["index.md"] = text

    sections.apply(pages)
    for name, text in pages.items():
        if name.endswith(".md"):
            text = corrections.apply(name, headings(discoveries.fix_links(text)))
        path = DOCS / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    print(f"Archive {entries[0][0]}: wrote {len(pages)} pages")


if __name__ == "__main__":
    main()
