"""Regenerate the wiki pages from a posted HSGF archive folder.

Usage: python3 tools/sync_archive.py "<archive folder>"

Only files and codes listed here are published. An unlisted code stops the
sync, so a private test code cannot reach the site by accident.
Hand-written pages (index.md, credits.md) are never touched.
"""
import csv
import re
import sys
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs"

GUIDES = """shot system|discoveries|wind guide|unlock conditions|hsg rank|passwords
tournament prizes|caddie dialogue trees|save file format|unused content
version differences|beta differences|early builds""".replace("\n", "|").split("|")
TABLES = """golfer names|caddie names|golfer stats|golfer stats (raw)|club and ball stats
impact windows|hole info|shop prices|vs xp table|passwords""".replace("\n", "|").split("|")
HISTORY = "timeline|records|critic reviews|videos|legacy|credits|box art".split("|")
CODES = {
    "SCUS-97401_D7F42600.pnach": ("USA version", [
        "Sam and Hubert near-hole lines",
        "Hardware renderer dark bar fix",
        r"Fun\Give me some sugar - caddies only",
        r"Uncap\Wind up to 255",
        r"Uncap\Chip-in bonus over 300 points",
        r"Uncap\Minigolf points - no 50 or 5 limit",
        "Gallery freeze fix",
        r"Fun\Copy victory poses in replays",
    ]),
    "SCUS-97401_235155D7.pnach": ("May 2004 alpha", ["Unlock All Menus"]),
}
VERSION = re.compile(r"^(\d+\.\d+)\s+([A-Z][a-z]{2} \d{1,2}, \d{4})\s+(\S.*)$")


def read(path):
    return path.read_text(encoding="utf-8-sig").replace("\r\n", "\n")


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def title(name):
    text = name[0].upper() + name[1:]
    return re.sub(r"\b(hsg|vs xp)\b", lambda m: m[0].upper(), text, flags=re.I)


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
    for line in read(path).splitlines():
        match = re.match(r"^\[(.+)\]\s*$", line)
        if match:
            name = match[1]
            if name in sections:
                raise SystemExit(f"duplicate code: {name}")
            sections[name] = []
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
           "Each code goes in a `.pnach` file with the name shown, in PCSX2's cheats folder.\n"]
    for filename, (game, approved) in CODES.items():
        out.append(f"## {game}\n\nFile: `{filename}`\n")
        for name, lines in codes(archive / "13-info" / filename, approved).items():
            about = [l.split("=", 1)[1] for l in lines if l.startswith("description=")]
            out.append(f"### {name.split(chr(92))[-1]}\n\n{' '.join(about)}\n")
            out.append(fence("\n".join([f"[{name}]"] + lines)))
    pages["codes.md"] = "\n".join(out)

    for folder, source, names in (("guides", "13-info", GUIDES), ("history", "15-history", HISTORY)):
        index = [f"# {folder.title()}\n"]
        for name in names:
            pages[f"{folder}/{slug(name)}.md"] = (
                f"# {title(name)}\n\n" + fence(read(archive / source / f"{name}.txt")))
            index.append(f"- [{title(name)}]({slug(name)}.md)")
        pages[f"{folder}/index.md"] = "\n".join(index) + "\n"

    index = ["# Tables\n"]
    for name in TABLES:
        with open(archive / "13-info" / f"{name}.csv", encoding="utf-8-sig", newline="") as f:
            rows = [r for r in csv.reader(f) if r]
        width = max(map(len, rows))
        rows = [[c.replace("|", "\\|").replace("\n", " ") for c in r] + [""] * (width - len(r)) for r in rows]
        rows.insert(1, ["---"] * width)
        pages[f"tables/{slug(name)}.md"] = f"# {title(name)}\n\n" + "\n".join(
            "| " + " | ".join(r) + " |" for r in rows) + "\n"
        index.append(f"- [{title(name)}]({slug(name)}.md)")
    pages["tables/index.md"] = "\n".join(index) + "\n"

    for name, text in pages.items():
        path = DOCS / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    print(f"Archive {entries[0][0]}: wrote {len(pages)} pages")


if __name__ == "__main__":
    main()
