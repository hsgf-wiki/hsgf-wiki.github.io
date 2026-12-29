"""Put each table on the page about the same thing, so nothing is listed twice.

sync_archive.py makes a page for every CSV file. The ones here move into another page, their old address
sends readers there, and the CSV download stays. Hand-written pages only need a "tables" marker.
"""
import re
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs"
# CSV name -> (page, heading there)
HOMES = {
    "golfer names": ("game/golfers", "Exact Numbers"), "golfer stats": ("game/golfers", "Exact Numbers"), "golfer stats (raw)": ("game/golfers", "Exact Numbers"),
    "caddie names": ("game/caddies", "File Codes"),
    "club and ball stats": ("game/items", "Club and Ball Numbers"), "shop prices": ("game/items", "All Shop Prices"),
    "passwords": ("guides/passwords", "All 102 Passwords"), "beta number changes": ("guides/beta-differences", "Golfer Stats"),
    "score records": ("history/records", "Best Scores"), "box art": ("history/box-art", "Serials and Barcodes"),
    "voice cast": ("history/credits", "Voice Cast"), "credits": ("history/credits", "Full Staff List"),
}
PRIZES = "guides/discoveries/prizes"
MARK = "<!-- tables -->\n"


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def address(name):
    page, heading = HOMES[name]
    return f"{page}/#{slug(heading)}"


def once(text, pattern, new, what):
    text, count = re.subn(pattern, lambda m: new, text, flags=re.S)
    if count != 1:
        raise SystemExit(f"merge: {what} found {count} times")
    return text


# European golfers whose voice files hold the same recordings as a North American golfer's.
SAME_VOICE = {"Musashi": ("Sam", "Dave Boat"), "Sakura": ("Misaki", "Kim Mai Guest"), "Chaos": ("Chaos", "Scott Bullock"),
              "Doggy": ("Regis", "Jess Harnell"), "Marion": ("Maya", "Tara Strong"), "Nina": ("Renee", "Dory Rosenthal"),
              "Z": ("Z", "Billy Brown"), "Jak": ("Jak", "Mike Erwin"), "Ratchet": ("Ratchet", "James Arnold Taylor")}


def voice(row):
    """Fill a voice cast row that has no actor."""
    row = [c.strip() for c in row]
    if row[3]:
        return row
    if row[0] == "Europe" and row[2] in SAME_VOICE:
        who, actor = SAME_VOICE[row[2]]
        return [*row[:3], actor, "", f"Same recordings as North America's {who}"]
    return [*row[:3], "Not found", "", ""]


def cells(table):
    return [re.split(r"(?<!\\) \| ", line[2:-2] if line.endswith(" |") else line) for line in table.splitlines()]


def redirect(old, new):
    """A small page at the old address."""
    to = "../" * (old.count("/") + 1) + new
    path = DOCS / old / "index.html"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f'<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><title>This page has moved</title>\n<meta name="robots" content="noindex">\n'
                    f'<meta http-equiv="refresh" content="0; url={to}"></head>\n<body><p>This page has moved <a href="{to}">here</a>.</p></body></html>\n')


def apply(pages):
    table, csv = {}, {}
    for name in HOMES:
        page = pages.pop(f"tables/{slug(name)}.md")
        table[name] = "\n".join(line for line in page.splitlines() if line.startswith("|"))
        csv[name] = re.search(r"\(\.\./(downloads/[^\n]+\.csv)\)", page)[1]
        redirect(f"tables/{slug(name)}", address(name))

    def data(name, note="", rows=None, heading=True):
        out = f"## {HOMES[name][1]}\n\n" if heading else ""
        return out + (note + "\n\n" if note else "") + f'[Download as CSV](../{csv[name]})\n\n<div class="data" markdown>\n\n{rows or table[name]}\n\n</div>\n'

    # Golfers: the letters are on the cards, so the table has the numbers behind them and the names of their files.
    names = {r[2]: r[:2] for r in cells(table["golfer names"])}
    raw = cells(table["golfer stats (raw)"])
    raw[0][0] = "golfer"
    names.update({"golfer": ["golfer code", "voice code"], "---": ["---", "---"]})
    rows = "\n".join("| " + " | ".join([r[0], *r[1:], *names[r[0]]]) + " |" for r in raw)
    pages["game/golfers.md"] += "\n" + data("golfer stats (raw)", "The North American numbers behind the letters. The codes are the names used in the game's files. "
        f"The letters are also in a [CSV file](../{csv['golfer stats']}), and so are the [codes](../{csv['golfer names']}).", rows)
    pages["game/caddies.md"] += "\n" + data("caddie names", "The names used in the North American game's files.")

    items = pages.get("game/items.md") or (DOCS / "game/items.md").read_text()
    if items.count(MARK) != 1:
        raise SystemExit("docs/game/items.md needs one tables marker")
    pages["game/items.md"] = items.split(MARK)[0] + MARK + "\n" + data("club and ball stats", "These are added to the golfer's own numbers.") + "\n" + data("shop prices")

    page = pages["guides/passwords.md"]
    old = page.split("## ALL 102 PASSWORDS\n")
    missing = [c for c in re.findall(r"<td>([A-Z]{6})</td>", old[-1]) if f"| {c} |" not in table["passwords"]]
    if len(old) != 2 or "\n## " in old[1] or missing:
        raise SystemExit(f"merge: the password list changed: {missing}")
    pages["guides/passwords.md"] = old[0] + data("passwords", "A **for sale** password puts the item in the shop, and you still have to buy it. "
        "A **full loyalty** password raises that golfer or caddie to full loyalty.")

    page = once(pages["history/records.md"], r'(?<=\n)<table>\n<tr><th>Course</th>.*?</table>\n\n<p>Links to every run[^\n]*</p>\n',
                data("score records", heading=False), "the best scores")
    pages["history/records.md"] = once(page, "When several players are listed, they are tied, earliest first", "Players with the same score are tied, earliest first", "the ties sentence")
    pages["history/box-art.md"] = once(pages["history/box-art.md"], r"(?=## NOT FOUND\n)", data("box art") + "\n", "Not Found")

    page = pages["history/credits.md"]
    start, end = page.index("## VOICE CAST: NORTH AMERICA\n"), page.index("## NORTH AMERICAN CREDITS\n")
    people = re.findall(r"<td>([^<]+)</td><td>([^<]+)</td>", page[start:end])
    missing = [p for p in people if p[1] != "none found" and f"| {p[0].removesuffix(' *')} | {p[1]} |" not in table["voice cast"]]
    silent = ", ".join(p[0] for p in people if p[1] == "none found")
    if missing or silent != "Mochi, Butch, Pipo Monkey" or page[end:].count("\n## EUROPE AND KOREA\n") != 1:
        raise SystemExit(f"merge: the voice cast changed: {missing} {silent}")
    note = ("The Japanese character names are the ones used in our English patch. Korea uses Europe's voice files. Behind The Voice Actors has no actor for Mochi, "
            "Butch, Pipo Monkey or 14 of the European roles. We compared the recordings on the discs, and nine of those European golfers have exactly the same ones as in North America, so they have the same actor. "
            "Mochi and Butch also share their recordings, but we don't know whose they are. That site puts some matching characters on one page, so Aimi, Yumi and Arthur in Europe are likely, not certain.")
    rows = "\n".join("| " + " | ".join(voice(r)) + " |" for r in cells(table["voice cast"]))
    pages["history/credits.md"] = (page[:start] + data("voice cast", note, rows) + "\n"
        + data("credits", "Every name in the ending movies, in the order they appear. Type a version, a job or a name to find it."))

    pages["guides/beta-differences.md"] = once(pages["guides/beta-differences.md"], r"(?=## VS MODE LEVELS\n)",
        f"[Download every number as CSV](../{csv['beta number changes']}). It also has four values whose use isn't known: Ratchet's first (1 -> 2) and third (0 -> 2), "
        "and Jak's third (0 -> 2) and fourth (0 -> 1).\n\n", "VS Mode Levels")

    # The prizes page in Discoveries had the same list as the guide. Its code details go at the end of the guide.
    page = pages.pop(f"{PRIZES}.md")
    details = page[page.rindex("<ul>"):].replace("../../../", "../../")
    pages["guides/tournament-prizes.md"] = pages["guides/tournament-prizes.md"].rstrip() + "\n\n### THE PRIZE DRAW, STEP BY STEP\n\n" + details
    redirect(PRIZES, "guides/tournament-prizes/")
    redirect("game/animals", "game/creatures/")
    for name, text in pages.items():
        if name.endswith(".md"):
            text = text.replace(f"{PRIZES}/", "guides/tournament-prizes/")
            if name == "guides/discoveries/index.md":
                text = text.replace('href="prizes/"', 'href="../tournament-prizes/"').replace("(prizes.md)", "(../tournament-prizes.md)")
            pages[name] = text
