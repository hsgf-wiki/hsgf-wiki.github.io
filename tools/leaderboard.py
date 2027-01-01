"""The Leaderboards: a menu page, one page per course and one per player, from speedrun.com and the scores in data/leaderboard.csv.

Usage: python tools/leaderboard.py [--fetch]

--fetch first downloads the current speedrun.com boards into data/speedrun-boards.csv.
Sony's top 100 of every official national tournament we have is in data/sony-rankings.csv. The rest comes from the table on the National Tournaments page.
Scores from anywhere else go in data/leaderboard.csv by hand, and Big Cup rounds in data/big-cup.csv. The best 10 rounds of Sony's other unofficial tournaments are in data/unofficial-rankings.csv. A link like proof/name.webp is a picture in docs/assets/img/proof/. Each player is listed once per board, with their best score.
A Japanese name needs its reading in data/name-readings.csv, unless it already has one in brackets.
A date like "by 2025-03-02" means the score was made on that day or earlier.
Speedrun.com doesn't list points, characters or Advanced Mode: what its videos show goes in data/run-details.csv.
"""
import collections
import csv
import datetime
import hashlib
import html
import json
import math
import re
import sys
import time
import unicodedata
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILES = {"other": ROOT / "data/leaderboard.csv", "speedrun": ROOT / "data/speedrun-boards.csv"}
BIG_CUP = ROOT / "data/big-cup.csv"   # not in FILES, so these rounds never reach the normal boards
OUT = ROOT / "docs/leaderboards"
API = "https://www.speedrun.com/api/v1/"
GAME, SCORE_ATTACK, TEE = "pdv7mkdw", "9d8z9mwd", "p85y365l"
TEES = {"Front": "le2em7kl", "Back": "q5v2gj2l"}
TEE_NAMES = {"Front": "Regular Tee", "Back": "Back Tee"}   # as in the game
# short name -> (speedrun.com level, par, wiki page, name in the game's rankings menu)
COURSES = {
    "Mt. Sakura": ("ewp7gklw", 72, "mt-sakura", "Mt. Sakura C.C."), "Aloha Beach": ("y9m5lkld", 72, "aloha-beach-resort", "Aloha Beach Resort"),
    "Western Valley": ("4958yl29", 72, "western-valley", "Western Valley C.C."), "Bagpipe": ("rdq1g5m9", 72, "bagpipe-classic", "Bagpipe Classic"),
    "United Forest": ("5d73lz59", 72, "united-forest", "United Forest G.C."), "Northern Fox": ("kwje31r9", 72, "northern-fox", "Northern Fox C.C."),
    "Day Dream": ("owo2lqvd", 72, "day-dream", "Day Dream G.C."), "Wild Green": ("xd1568qw", 72, "wild-green", "Wild Green C.C."),
    "Silk Road": ("ewpqe0l9", 72, "silk-road-classic", "Silk Road Classic"), "Blue Lagoon": ("y9mpy1l9", 72, "blue-lagoon", "Blue Lagoon C.C."),
    "Fujizakura": ("5wkr8159", 71, "fujizakura", "Fujizakura C.C."), "Kawana Hotel": ("592o3ngd", 71, "kawana-hotel", "Kawana Hotel G.C."),
    "Samurai Golf Club": ("n93xnj29", 27, "samurai-golf-club", "Samurai G.C."),
}
MINIGOLF = {"Mini Golf 1": "9kv1q63k", "Mini Golf 2": "9d8zoewd"}
# Best proof first. It decides which score is shown when a player has the same score and points twice.
PROOF = ["Video", "Scorecard", "Record screen", "Sony's ranking", "40UP", "Hiro's leaderboard"]
SAME = {"K": "K_", "puni_9140": "ぷに (puni_9140)", "ぷに (Puni)": "ぷに (puni_9140)", "鴉（カラス）": "鴉(カラス) (Karasu)", "ベアー": "ベア― (Bear)"}   # one player under two names (all of ベアー's best tournament scores are on Hiro's page as ベア―)
# The order of the pictures in assets/img/misc/heads.webp: Minna no Golf 4's golfers, then the American game's
HEADS = ("Aya Kazuma Purin Musashi Sakura Garuda Bronson Doggie Marion Falcon Nina Z Suzuki Hitomi Sylvia Leila Cougar Vader Nanako Gonzou Shark Gloria Rin Rose "
         "Phoebe Mike Emma Sam Misaki Brad Chaos Regis Maya - Renee - Mel Allan Tiffany Kamala Toni T-Bone Lin Louise Zeus Hubert Ratchet Jak").split()
# The icons players picked for Hiro's leaderboard
# Players who asked for a certain golfer as their picture. Everyone else gets the one they use most.
PICKED = {"26Steps": "Hubert"}
ICONS = {"HY3": "Vader", "ラセツ (Rasetsu)": "Leila", "うえさん (Uesan)": "Rose", "あい (Ai)": "Gloria", "K_": "Rose", "ぷに (puni_9140)": "Aya", "あおずきん (Aozukin)": "Sakura",
         "ゆき (Yuki)": "Sylvia", "RYO": "Rose", "アマデウス (Amadeus)": "Z", "ひろうち９２ｔ (Hiro)": "Purin", "むーち (Muuchi)": "Sakura", "もっぴー (Moppii)": "Gloria",
         "しゅんY12 (Shun Y12)": "Cougar", "紅蓮 (Guren)": "Falcon", "ナカケンカイザー (Nakaken Kaiser)": "Rose"}


def board(url):
    request = urllib.request.Request(API + url, headers={"User-Agent": "hsgf-wiki"})
    data = json.load(urllib.request.urlopen(request, timeout=30))["data"]
    time.sleep(0.7)
    names = {p.get("id"): p["names"]["international"] for p in data["players"]["data"] if "names" in p}
    for place in data["runs"]:
        run = place["run"]
        who = run["players"][0]
        video = ((run["videos"] or {}).get("links") or [{"uri": ""}])[0]["uri"]
        video = re.sub(r"\?&", "?", re.sub(r"(?<=[?&])(si|is|feature)=[^&]*", "", video)).rstrip("?&")   # without YouTube's share codes
        yield {"score": round(run["times"]["primary_t"] * 1000), "player": who.get("name") or names[who["id"]], "date": run["date"],
               "proof": "Video", "note": "", "platform": "Emulator" if run["system"]["emulated"] else "Console", "link": run["weblink"], "video": video}


def fetch():
    rows = []
    for course, (level, par, *_) in COURSES.items():
        for tee, value in TEES.items():
            for run in board(f"leaderboards/{GAME}/level/{level}/{SCORE_ATTACK}?var-{TEE}={value}&embed=players"):
                rows.append({"course": course, "tee": tee, **run, "score": run["score"] - par})
    for course, category in MINIGOLF.items():
        rows += [{"course": course, "tee": "", **run} for run in board(f"leaderboards/{GAME}/category/{category}?embed=players")]
    with FILES["speedrun"].open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def read(name):
    with (ROOT / "data" / name).open(encoding="utf-8") as file:
        return list(csv.reader(file))


READINGS = dict(read("name-readings.csv")[1:])


def full_name(name):
    """The name the player uses, with its reading in brackets if it's Japanese"""
    if name in SAME:
        return SAME[name]
    if re.search(r"\([^)]*[A-Za-z0-9]", name) or not re.search("[\u3040-\u309a\u30a1-\u30fa\u3400-\u9fff]", name):
        return name
    if name not in READINGS:
        raise SystemExit(f"{name} needs a reading in data/name-readings.csv")
    return f"{name} ({READINGS[name]})"


# Scores in Sony's lists that stay off the boards: 6,400 points is about 1,500 more than any other -20 in that tournament
LEFT_OUT = {("1", "ＬＡＩＮ")}


def tournaments():
    """{number: (golfer, what a score from it has in common with the others)} from the table on the National Tournaments page

    The date is the month in the middle, because each tournament ran for about 20 days."""
    text = (ROOT / "docs/history/national-tournaments.md").read_text(encoding="utf-8")
    text = text[text.index("## Official Tournaments"):text.index("## Unofficial Tournaments")]
    out = {}
    for line in re.findall(r"^\| \d+ \|.*", text, re.M):
        number, _, start, course, tee, golfer, _, rules, _, best = (x.strip() for x in line.strip("|").split("|"))
        middle = datetime.datetime.strptime(start.replace("&nbsp;", " "), "%b %d, %Y") + datetime.timedelta(10)
        end = "th" if number[-2:] in ("11", "12", "13") else {"1": "st", "2": "nd", "3": "rd"}.get(number[-1], "th")
        rules = rules.split(", ") if rules else []
        link = re.search(r"\((http\S+)\)", best)
        out[number] = golfer, {"course": course, "tee": tee, "mode": "Advanced" if "Advanced Mode" in rules else "", "date": f"{middle:%Y-%m}", "proof": "Sony's ranking",
                               "note": ", ".join([f"{number}{end} national tournament", *(x[0].lower() + x[1:] for x in rules if x != "Advanced Mode")]), "link": link and link[1]}
    return out


def load(paths=tuple(FILES[x] for x in ("speedrun", "other"))):
    rows = []
    for path in paths:
        with path.open(encoding="utf-8") as file:
            rows += [{"platform": "", "points": "", "mode": "", "character": "", **row, "score": int(row["score"])} for row in csv.DictReader(file)]
    official = tournaments()
    if FILES["other"] in paths:
        # We don't know the tee of two tournaments, so their scores can't go on a board.
        rows += [{"platform": "", "character": "", **official[number][1], "player": player, "score": int(score), "points": points}
                 for number, player, score, points in read("sony-rankings.csv")[1:] if official[number][1]["tee"] in TEES and (number, player) not in LEFT_OUT]
    details = {link: rest for link, *rest in read("run-details.csv")[1:]}
    played = collections.defaultdict(collections.Counter)
    for row in rows:
        if row["proof"] not in PROOF:
            raise SystemExit(f"unknown proof: {row}")
        if row["proof"] in ("Sony's ranking", "40UP", "Hiro's leaderboard"):   # These only have console scores
            row["platform"] = "Console"
        row["player"] = full_name(row["player"])
        for key, value in zip(("points", "character", "mode"), details.get(row["link"], ())):
            row[key] = row[key] or value
        if details.get(row["link"], ("",))[-1]:   # the video shows another score than speedrun.com
            row["score"] = int(details[row["link"]][-1])
        number = re.match(r"(\d+)\w\w national tournament", row["note"])
        if number and not row["character"] and number[1] in official and official[number[1]][0] in HEADS:   # one golfer for everyone
            row["character"] = official[number[1]][0]
        row["link"] = row.get("video") or row["link"]
        if row["character"] and row["proof"] == "Video":
            played[row["player"]][row["character"]] += 1
    for row in rows:
        usual = played[row["player"]].most_common(1)
        row["sure"] = bool(row["character"])
        row["character"] = row["character"] or ICONS.get(row["player"]) or (usual[0][0] if usual else "")
        if row["character"] and row["character"] not in HEADS:
            raise SystemExit(f"unknown character: {row}")
    return rows


def ranking(rows, course, tee, mode=""):
    """[(place, row, the player's best video if the row isn't one)]

    Players with the same score are ranked by points. If a source has no points, its players share the place after the ones who have them."""
    up = -1 if course in MINIGOLF else 1
    rank = lambda r: (up * r["score"], -int(r["points"] or 0))
    best, video = {}, {}
    for row in sorted((r for r in rows if (r["course"], r["tee"], r["mode"]) == (course, tee, mode)),
                      key=lambda r: (*rank(r), PROOF.index(r["proof"]), r["date"] or "9", r["player"])):
        best.setdefault(row["player"], row)
        if row["proof"] == "Video":
            video.setdefault(row["player"], row)
    order = list(best.values())
    ranks = [rank(r) for r in order]
    return [(ranks.index(rank(r)) + 1, r, v if (v := video.get(r["player"])) is not r else None) for r in order]


def minus(score):
    return f"{score:+d}" if score else "E"


def emblem(course, up):
    return f'<img src="{up}assets/img/emblems/{COURSES[course][2]}.webp" alt="" width="40" height="28">' if course in list(COURSES)[:12] else ""


# How wide each course's name is in ranking-names.webp, the game's own lettering
NAME_WIDTHS = 185, 233, 233, 187, 216, 215, 188, 185, 203, 201, 181, 224


def picker():
    """The course list from the game's online rankings (ranking-courses.webp has the game's own boxes, and phones get bigger ones)."""
    menu = "".join(f'<a class="art" style="--x:{i // 6};--y:{i % 6}" href="{COURSES[c][2]}/">{emblem(c, "../")}<b>{short(COURSES[c][3])}</b></a>' for i, c in enumerate(list(COURSES)[:12]))
    more = "".join(f'<a href="{link}/"><b>{name}</b></a>' for link, name in (("samurai-golf-club", "Samurai G.C."), ("mini-golf", "Mini Golf"), ("big-cup", "Big Cup"), ("unofficial-tournaments", "Unofficial"), ("players", "Players")))
    return ('<div class="ranking picker"><p class="top">HSGF! Rankings Top 100</p><p class="bar"><b>Current Rankings</b></p>'
            f"<div>{menu}</div><div class=\"more\">{more}</div></div>")


def places(rows):
    """{player: [(course, tee, mode, place, row, video)]}"""
    out = collections.defaultdict(list)
    for mode in ("", "Advanced"):
        for course in [*COURSES, *MINIGOLF]:
            for tee in TEES if course in COURSES else [""]:
                for place, row, video in ranking(rows, course, tee, mode):
                    out[row["player"]].append((course, tee, mode, place, row, video))
    return out


ADDRESSES = {}   # players whose reading is another player's too


def address(player):
    """The name in brackets, or a name without Japanese letters, or a code made from it"""
    if player in ADDRESSES:
        return ADDRESSES[player]
    plain = re.search(r"\(([ -~]+)\)$", player)
    plain = plain[1] if plain else unicodedata.normalize("NFKC", player)
    name = re.sub(r"[^a-z0-9]+", "-", plain.lower()).strip("-")
    return name if name and plain.isascii() else "player-" + hashlib.sha1(player.encode()).hexdigest()[:6]


def named(player, has_page, up="../"):
    return f'<a href="{up}players/{address(player)}/">{html.escape(player)}</a>' if player in has_page else html.escape(player)


# What Japan calls the two courses that have another name in the American game
JAPAN = {"Day Dream": "ワンダーランドＣ．Ｃ．", "Samurai Golf Club": "松風ゴルフクラブ"}


def head(name, up="../../"):
    if not name:
        return ""
    i = HEADS.index(name)
    return f'<a class="head" href="{up}game/golfers/{name.lower()}/" title="{name}" aria-label="{name}" style="--x:{i % 8};--y:{i // 8}"></a>'


def status_of(row, video):
    """What's special about the round. Playing on a PS2 isn't, so the notes on the page say it once."""
    par = row["course"] in COURSES
    note = html.escape(row["note"][:1].upper() + row["note"][1:])
    note = re.sub(r"^(\d+)(\w\w) national tournament", lambda m: f'<abbr title="{m[0]}">NT{m[1]}</abbr>', note)
    parts = [x for x in ('<abbr title="Played on an emulator">EMU</abbr>' if row["platform"] == "Emulator" else "", note) if x]
    if video:
        text = f"{'player' if parts else 'Player'} has {minus(video['score']) if par else video['score']} on video"
        parts.append(f'<a href="{html.escape(video["link"])}">{text}</a>' if video["link"] else text)
    return ", ".join(parts)


def day(row):
    """The date, or the month after "by" if we only know the score is from then or earlier"""
    date = row["date"]
    return f'<abbr title="Made on or before {date[3:]}">{date[:10]}</abbr>' if date.startswith("by ") else date


def records(rows, course, tee, mode=""):
    """Every dated score that beat all the earlier ones, newest first. A month counts as its last day."""
    up = -1 if course in MINIGOLF else 1
    when = lambda r: (r["date"].removeprefix("by ") + "-99-99")[:10]
    best, out = None, []
    for row in sorted((r for r in rows if (r["course"], r["tee"], r["mode"]) == (course, tee, mode) and r["date"]),
                      key=lambda r: (when(r), up * r["score"], -int(r["points"] or 0), r["date"].startswith("by "), PROOF.index(r["proof"]))):
        if best is None or up * row["score"] < best:
            best = up * row["score"]
            out.append(row)
    return out[::-1]


def history(rows, course, tee, mode="", has_page=()):
    """The records of one board as HTML"""
    par = course in COURSES
    lines = [f'<tr><td class="d">{day(r)}</td><td class="p">{named(r["player"], has_page)}</td>' + (f'<td class="n s z">{linked(r, minus(r["score"]))}</td>' if par else "")
             + f'<td class="n t {"x" if par else "z"}">{r["points"] if par else linked(r, r["score"])}</td><td class="h x">{head(r["character"])}</td><td class="u x">{status_of(r, None)}</td><td class="x">{proof_of(r)}</td></tr>' for r in records(rows, course, tee, mode)]
    title = f"{TEE_NAMES[tee]}{', Advanced Mode' if mode else ''}" if tee else course
    return (f'<div class="ranking history" data-search-exclude><p class="bar"><strong>{title}</strong></p>\n<table><thead><tr><th><i>Date</i></th><th class="p"><i class="art">Player</i></th>' + ('<th class="s"><i class="art">Score</i></th>' if par else "")
            + f'<th class="t{" x" if par else ""}"><i class="art">Points</i></th><th class="x"></th><th class="u x"><i class="art">Status</i></th><th class="x"><i>Proof</i></th></tr></thead><tbody>\n' + "\n".join(lines) + "\n</tbody></table></div>")


HISTORY = "## Record History\n\nEach score that beat every earlier one we have a date for, newest first. Many old scores were never saved, so there may have been others in between.\n\n"


def side(*links):
    """Links under the page's name in the side menu (overrides/partials/toc.html)"""
    return "---\nside:\n" + "".join(f"  - {{title: {title}, url: {url}}}\n" for title, url in links) + "---\n\n"


BOARD_HELP = ("How to read the boards", '"leaderboards/#how-to-read-them"')


STEP = 100   # rows a long board shows at first


def in_parts(lines):
    """The heading and rows of a table, with the rows after the first ones hidden until they're needed (tables.js), so a long board opens fast on phones."""
    first = next(i for i, x in enumerate(lines) if x.endswith("<tbody>")) + 1
    head, rows = lines[:first], lines[first:]
    parts = ["\n".join(rows[i:i + STEP]) for i in range(0, len(rows), STEP)]
    return "\n".join([*head, "\n</tbody><tbody hidden>\n".join(parts), "</tbody></table></div>"])


def table(rows, course, tee, mode="", has_page=(), label=""):
    """One board as HTML, laid out like the game's online ranking screen."""
    par = course in COURSES
    right = f'<b class="tee {tee.lower()}"><span class="art">{TEE_NAMES[tee]}</span></b>' if tee else f"<b>{label}</b>" if label else ""
    i = list(COURSES).index(course) if par else 12
    art = f' class="art" style="--x:{i // 6};--y:{i % 6};--w:{NAME_WIDTHS[i]}"' if i < 12 else ""
    out = [f'<div class="ranking" data-search-exclude><p class="bar"><strong{art}>{COURSES[course][3] if par else course}</strong>{right}</p>',
           '<table><thead><tr><th></th><th class="p"><i class="art">Player</i></th>' + ('<th class="s"><i class="art">Score</i></th>' if par else "")
           + '<th class="t"><i class="art">Points</i></th><th></th><th class="u x"><i class="art">Status</i></th><th class="x"><i>Date</i></th><th class="x"><i>Proof</i></th></tr></thead><tbody>']
    for place, row, video in ranking(rows, course, tee, mode):
        score = f'<td class="n s">{linked(row, minus(row["score"]))}</td>' if par else ""
        out.append(f'<tr><td class="n">{place}</td><td class="p">{named(row["player"], has_page)}</td>{score}<td class="n t">{row["points"] if par else linked(row, row["score"])}</td>'
                   f'<td class="h z">{head(row["character"])}</td><td class="u x">{status_of(row, video)}</td><td class="d x">{day(row)}</td>'
                   f'<td class="x">{proof_of(row)}</td></tr>')
    return in_parts(out)


def totals():
    """Hiro's leaderboard on June 14, 2026: https://hiro-games.digick.jp/mingol/mg4_Record_260614.htm"""
    lines = "".join(f'<tr><td class="n">{place}</td><td class="p">{html.escape(full_name(name))}</td><td class="n s">{total}</td><td class="h">{head(ICONS.get(full_name(name), ""), "../")}</td></tr>'
                    for place, name, total in read("hiro-totals.csv")[1:])
    return ('<div class="ranking" data-search-exclude><p class="bar"><strong>Hiro\'s Leaderboard</strong><b>June 14, 2026</b></p>\n<table><thead><tr><th></th><th class="p"><i class="art">Player</i></th>'
            f'<th class="s"><i>Total</i></th><th></th></tr></thead><tbody>{lines}</tbody></table></div>')


def so_far(boards, mode):
    """A player's best scores added up, and how many of the 24 boards they're on"""
    scores = [b[4]["score"] for b in ranked(boards) if b[2] == mode]
    return sum(scores), len(scores)


def total(boards, mode):
    """The same sum, only for players on all 24 boards"""
    score, count = so_far(boards, mode)
    return score if count == 24 else None


def total_cell(score, count):
    if not count:
        return '<td class="n k x"></td>'
    return f'<td class="n k x{"" if count == 24 else " part"}" title="{count} of 24 boards">{minus(score)}</td>'


SITE = "https://hsgf-wiki.github.io/"


def proof_of(row, up="../../"):
    """A link to the source, or to our copy of the picture if it's from Discord, where only members can open it."""
    if row["link"].startswith("proof/"):
        return f'<a href="{up}assets/img/{row["link"]}" target="_blank">{row["proof"]}</a>'
    return f'<a href="{html.escape(row["link"])}">{row["proof"]}</a>' if row["link"] else row["proof"]


def short(name):
    """A course's name, without its C.C. on phones"""
    return re.sub(r" ([CG]\.C\.|Resort|Classic)$", r'<span class="x"> \1</span>', name)


def linked(row, text, up="../../"):
    """A score that links to its proof, because phones don't show the Proof column"""
    link = up + "assets/img/" + row["link"] if row["link"].startswith("proof/") else html.escape(row["link"])
    return f'<a href="{link}"{' target="_blank"' if row["link"].startswith("proof/") else ""} title="{row["proof"]}">{text}</a>' if link and text else text


def ranked(boards):
    """The boards that count for the rating, first places, top 10s and best places. Samurai has too few players to be fair."""
    return [b for b in boards if b[0] in list(COURSES)[:12]]


def rating(boards):
    """100 for a 1st and 10% less for each place after it, added up over the boards that count"""
    return round(sum(100 * .9 ** (b[3] - 1) for b in ranked(boards)), 6)


# Phones leave out the cells marked x, and z is the last cell they show (retro.css)
def player_pages(found, cups):
    about = {name: (text, links) for name, text, links in read("players.csv")[1:]}
    out, listed = {}, []
    for player, boards in found.items():
        firsts, tens = sum(b[3] == 1 for b in ranked(boards)), sum(b[3] <= 10 for b in ranked(boards))
        listed.append((-rating(boards), -firsts, -tens, min(b[3] for b in ranked(boards) or boards), -len(boards), player))
    listed.sort()
    order = [x[:5] for x in listed]
    overall = {x[5]: order.index(x[:5]) + 1 for x in listed}
    listing = ['<div class="ranking" data-search="players" data-search-exclude><p class="bar"><strong>Players</strong></p>\n<table><thead><tr><th></th><th class="p"><i class="art">Player</i></th><th></th><th title="100 points for each 1st place, and 10% less for each place after that, added up over the boards for the 12 main courses"><i>Rating</i></th><th><i>1sts</i></th><th><i>Top&nbsp;10s</i></th>'
             '<th class="x" title="Out of 48: the 12 main courses, from both tees, in Normal and Advanced Mode"><i>Boards</i></th><th class="x"><i>Total</i></th><th class="x"><i>Advanced</i></th></tr></thead><tbody>']
    for player in [*(x[5] for x in listed), *sorted(cups.keys() - found.keys())]:
        boards = found.get(player, [])
        firsts, tens = sum(b[3] == 1 for b in ranked(boards)), sum(b[3] <= 10 for b in ranked(boards))
        faces = collections.Counter(b[4]["character"] for b in boards or cups[player] if b[4]["character"])
        face = PICKED.get(player) or (faces.most_common(1)[0][0] if faces else "")
        sums = [so_far(boards, mode) for mode in ("", "Advanced")]
        if boards:
            listing.append(f'<tr><td class="n">{overall[player]}</td><td class="p">{named(player, found, "")}</td><td class="h">{head(face, "../../")}</td><td class="n k">{math.ceil(rating(boards))}</td><td class="n k">{firsts}</td><td class="n k z">{tens}</td>'
                         f'<td class="n k x">{len(ranked(boards))}</td>' + "".join(total_cell(*x) for x in sums) + "</tr>")
        else:
            listing.append(f'<tr><td class="n"></td><td class="p">{named(player, cups, "")}</td><td class="h">{head(face, "../../")}</td><td class="n k"></td><td class="n k"></td><td class="n k z"></td>' + '<td class="n k x"></td>' * 3 + "</tr>")
        text, links = about.get(player, ("", ""))
        facts = [("Overall", f"{overall[player]:,} of {len(listed):,}"), ("Rating", f"{math.ceil(rating(boards))}"), ("Boards", f"{len(ranked(boards))} of 48"), ("Best place", min(b[3] for b in ranked(boards) or boards)), ("First places", firsts), ("Top 10s", tens)] if boards else []
        facts += [(label, minus(score) + ("" if count == 24 else f" <small>({count} of 24 boards)</small>")) for label, (score, count) in zip(("Total", "Advanced total"), sums) if count]
        # The site's search only has the players on many boards. The Players page has a search box for everyone.
        parts = [("" if len(boards) > 2 else "---\nsearch:\n  exclude: true\n---\n\n") + "# " + html.escape(player).replace("\\", "&#92;"), '<div class="player">' + head(face, "../../../") + "<div>" + (f"<p>{html.escape(text)}</p>" if text else "")
                 + '<dl>' + "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in facts) + "</dl></div></div>"]
        if links:
            parts.append(" · ".join(f"[{name.replace(chr(45), chr(32))}]({link})" for name, link in (x.split(" ") for x in links.split("|"))))
        for mode in ("", "Advanced", "Big Cup"):
            mine = [b for b in [*boards, *cups.get(player, ())] if b[2] == mode]
            if not mine:
                continue
            title = {"": "Normal Mode", "Advanced": "Advanced Mode"}.get(mode, mode)
            lines = [f'<div class="ranking" data-search-exclude><p class="bar"><strong>{title}</strong></p>\n<table><thead><tr><th></th><th class="p"><i>Course</i></th><th><i>Tee</i></th><th class="s"><i class="art">Score</i></th>'
                     '<th class="t"><i class="art">Points</i></th><th class="x"></th><th class="u x"><i class="art">Status</i></th><th class="x"><i>Date</i></th><th class="x"><i>Proof</i></th></tr></thead><tbody>']
            for course, tee, _, place, row, video in mine:
                par = course in COURSES
                link = "big-cup/" if mode == "Big Cup" else f"{COURSES[course][2]}/" if par else "mini-golf/"
                lines.append(f'<tr><td class="n">{place}</td><td class="c"><a href="../../{link}">{short(COURSES[course][3]) if par else course}</a></td><td>{TEE_NAMES.get(tee, "").replace(" Tee", "")}</td>'
                             f'<td class="n s">{linked(row, minus(row["score"]), "../../../") if par else ""}</td><td class="n t z">{row["points"] if par else linked(row, row["score"], "../../../")}</td><td class="h x">{head(row["character"], "../../../")}</td>'
                             f'<td class="u x">{status_of(row, video)}</td><td class="d x">{day(row)}</td><td class="x">{proof_of(row, "../../../")}</td></tr>')
            parts.append("\n".join([*lines, "</tbody></table></div>"]))
        parts.append("[All players](index.md). [How to read the boards](../index.md#how-to-read-them).")
        out[f"players/{address(player)}.md"] = "\n\n".join(parts) + "\n"
    out["players/index.md"] = (f"# Players\n\nAll {len(listed):,} players on the [Leaderboards](../index.md), sorted by **rating**. On each board, 1st place gives 100 points, and every place after that gives 10% less: 90 for 2nd, 81 for 3rd, about 39 for 10th. A player's rating is all of those added up, so playing more boards helps, but high places count most. Only the 12 main courses count, because Samurai G.C. and Mini Golf have few players. That order is a player's **overall** place. **Boards** is how many of those courses' 48 boards a player is on, from both tees in Normal and Advanced Mode. The {len(cups.keys() - found.keys())} players who only have [Big Cup](../big-cup.md) rounds are at the end, without a place.\n\nSony's rankings only had names, so two people who used the same name share a page here.\n\n**Total** and **Advanced** add up a player's best scores on the 12 main courses from both tees, 24 boards in all. A gray total is missing some of them, so it can't be compared with the others. Point at a total to see how many boards it covers.\n\n"
                               + in_parts(listing).replace('href="players/', 'href="') + "\n")
    return out


def scenery(number):
    """The course's picture, behind the page on screens wide enough to show it"""
    return f'<div class="scenery" style="background-image:url(../../assets/img/courses/{number:02}.webp)"></div>\n\n'


def tab(name, *boards):
    return f'=== "{name}"\n\n' + "\n\n".join("\n".join(f"    {line}" for line in board.split("\n")) for board in boards)


# The tournament each course's Big Cup rounds from Sony come from: its name, when it was held and who could play
BIG_CUPS = {"Mt. Sakura": ("Mingol Beginners' Cup", "October 2005", "any golfer"), "Bagpipe": ("Bon Dance Tournament", "August 2004", "only Vader"),
            "Northern Fox": ("Carnation Cup", "April 2005", "any woman"), "Wild Green": ("Kannazuki Classic", "October 2004", "only Rose"), "Fujizakura": ("Mother's Day Ladies", "May 2004", "any woman")}


def big_cups():
    """{course: rows}. Both tees share a board, so the tee is under Status."""
    rows, out = load([BIG_CUP]), {}
    for row in rows:
        if row["tee"] == "Back" and not row["sure"] and BIG_CUPS[row["course"]][2] == "any woman":   # the usual pick may be a man
            row["character"] = ""
        row["note"], row["tee"] = TEE_NAMES[row["tee"]], ""
        out.setdefault(row["course"], []).append(row)
    return {course: out[course] for course in COURSES if course in out}


def big_cup(has_page):
    tabs = []
    for course, rows in big_cups().items():
        boards = [table(rows, course, "", "", has_page, "Big Cup")]
        if course in BIG_CUPS:
            name, when, who = BIG_CUPS[course]
            boards.append(f"The back tee rounds from Sony's rankings are from the {name} in {when}. It allowed {who}.")
        tabs.append(tab(course, *boards))
    return "\n\n".join(tabs)


def unofficial(has_page):
    """The unofficial tournaments with other special rules than the Big Cup, under their courses"""
    text = (ROOT / "docs/history/national-tournaments.md").read_text(encoding="utf-8")
    scores, tabs = collections.defaultdict(list), collections.defaultdict(list)
    for number, *rest in read("unofficial-rankings.csv")[1:]:
        scores[number].append(rest)
    for line in re.findall(r"^\| \d+ \|.*", text[text.index("## Unofficial Tournaments"):], re.M):
        number, name, start, course, tee, golfer, _, rule, best = (x.strip() for x in line.strip("|").split("|"))
        if number not in scores:
            continue
        start, link = start.replace("&nbsp;", " "), re.search(r"\((http\S+)\)", best)[1]
        middle = datetime.datetime.strptime(start, "%b %d, %Y") + datetime.timedelta(10)
        rows = [{"course": course, "tee": "", "mode": "", "player": full_name(player), "score": int(score), "points": points, "character": golfer if golfer in HEADS else "", "sure": True,
                 "date": f"{middle:%Y-%m}", "proof": "Sony's ranking", "note": "", "platform": "Console", "link": link} for player, score, points in scores[number]]
        rule = {"Not known": "We don't know its special rule"}.get(rule, rule.replace("+2 for", "+2 strokes for"))
        who = {"Any": "Any golfer", "Any man": "Any man", "Any woman": "Any woman"}.get(golfer, f"Only {golfer}")
        tabs[course].append(f"**{name}:** {rule}. {who}. {TEE_NAMES.get(tee, 'Tee not known')}. Started {start}. [Sony's top 100]({link}).\n\n" + table(rows, course, "", "", has_page, name))
    return "\n\n".join(tab(course, *tabs[course]) for course in COURSES if course in tabs)


def spread(rows, mode):
    """How many scores of each kind are on the 24 boards of the main courses. Scores past -10 share the last line."""
    count = collections.Counter(min(row["score"], -9) for course in list(COURSES)[:12] for tee in TEES for _, row, _ in ranking(rows, course, tee, mode))
    whole, most, sofar, lines = sum(count.values()), max(count.values()), 0, []
    for score in range(min(count), -8):
        n = count[score]
        sofar += n
        share = 100 * sofar / whole
        name = "-9 or higher" if score == -9 else minus(score)
        lines.append(f'<tr><td>{name}</td><td><i style="width:{100 * n / most:.4g}%"></i></td><td>{n:,}</td><td>{share:.{2 if share < 1 else 0}f}%</td></tr>')
    return ('<div class="spread"><table><thead><tr><th>Score</th><th aria-label="Bar"></th><th>Scores</th><th>This or better</th></tr></thead><tbody>' + "".join(lines) + f"</tbody></table></div>\n\n{whole:,} scores in all.")


def pages(rows):
    """{file name: text}"""
    found = places(rows)
    cups = collections.defaultdict(list)
    for course, board in big_cups().items():
        for place, row, video in ranking(board, course, ""):
            cups[row["player"]].append((course, "", "Big Cup", place, row, video))
    has_page = {*found, *cups}
    # If two players share an address, the one on more boards keeps it, and the others get a code after theirs.
    taken = set()
    for player in sorted(has_page, key=lambda p: (-len(found.get(p, ())), p)):
        if (plain := address(player)) in taken:
            ADDRESSES[player] = f"{plain}-{hashlib.sha1(player.encode()).hexdigest()[:4]}"
        taken.add(plain)
    out = player_pages(found, cups)
    for course, (_, par, link, name) in COURSES.items():
        tabs = [tab(TEE_NAMES[tee], table(rows, course, tee, "", has_page)) for tee in TEES]
        if any(r["course"] == course and r["mode"] for r in rows):
            tabs.append(tab("Advanced Mode", *(table(rows, course, tee, "Advanced", has_page) for tee in TEES if ranking(rows, course, tee, "Advanced"))))
        boards = [history(rows, course, tee, mode, has_page) for mode in ("", "Advanced") for tee in TEES if ranking(rows, course, tee, mode)]
        out[f"{link}.md"] = (side((f"Course info (par {par})", f"game/courses/{link}/"), BOARD_HELP) + f"# {name} {{: .on-board }}\n\n"
                             + scenery(list(COURSES).index(course) + 1) + "\n\n".join(tabs) + "\n\n" + HISTORY + "\n\n".join(boards) + "\n")
    out["mini-golf.md"] = (side(*((f"About {c}", f"game/courses/{c.lower().replace(' ', '-')}/") for c in MINIGOLF), BOARD_HELP) + "# Mini Golf\n\nHigher is better here.\n\n" + scenery(14)
                           + "\n\n".join(f"## {course}\n\n{table(rows, course, '', '', has_page)}" for course in MINIGOLF)
                           + "\n\n" + HISTORY + "\n\n".join(history(rows, course, "", "", has_page) for course in MINIGOLF) + "\n")
    out["big-cup.md"] = (ROOT / "data/big-cup.md").read_text(encoding="utf-8").replace("{{BOARDS}}", big_cup(has_page))
    out["unofficial-tournaments.md"] = (ROOT / "data/unofficial-tournaments.md").read_text(encoding="utf-8").replace("{{BOARDS}}", unofficial(has_page))
    text = (ROOT / "data/leaderboard.md").read_text(encoding="utf-8")
    for mark, value in {"PICKER": picker(), "TOTALS": totals(), "TOTAL": video_total(rows, "NawidNation"),
                        "SPREAD": "\n\n".join(tab(name, spread(rows, mode)) for name, mode in (("Normal Mode", ""), ("Advanced Mode", "Advanced")))}.items():
        text = text.replace("{{" + mark + "}}", value)
    out["index.md"] = text
    return out


def feature(rows):
    """The panel about the Leaderboards on the homepage"""
    found = places(rows)
    normal = [r for r in rows if r["course"] in COURSES and not r["mode"]]
    first = lambda some: min(some, key=lambda r: (r["score"], -int(r["points"] or 0)))
    sums = {mode: min((t, player) for player, boards in found.items() if (t := total(boards, mode)) is not None) for mode in ("", "Advanced")}
    face = lambda player: PICKED.get(player) or collections.Counter(b[4]["character"] for b in found[player] if b[4]["character"]).most_common(1)[0][0]
    cards = [(label, r["score"], r["player"], r["character"], f"{COURSES[r['course']][3]}, {r['date'][-10:][:4]}", list(COURSES).index(r["course"]) + 1, COURSES[r["course"]][2])
             for label, r in (("Best round", first(normal)), ("Best on video", first(r for r in normal if r["proof"] == "Video")), ("Best in Advanced Mode", first(r for r in rows if r["mode"])))]
    cards.insert(2, ("Best total", sums[""][0], sums[""][1], face(sums[""][1]), "All 12 courses, both tees", 10, f"players/{address(sums[''][1])}"))
    lines = "".join(f'<a href="leaderboards/{link}/" style="--course:url(../assets/img/courses/{picture:02}.webp)"><em>{label}</em><b>{minus(score)}</b><span><i class="face" style="--x:{HEADS.index(who) % 8};--y:{HEADS.index(who) // 8}"></i><strong>{html.escape(player)}</strong></span><small>{where}</small></a>'
                    for label, score, player, who, where, picture, link in cards)
    return (f'<div class="feature"><p class="title"><span class="new">NEW</span> <a href="leaderboards/">Leaderboards</a></p>'
            f"<p>{sum(map(len, found.values())):,} scores from {len(found):,} players, from Sony's 2004 rankings to this year's best rounds. Who holds the record on your favorite course?</p>"
            f'<div class="records">{lines}</div><p class="go"><a href="leaderboards/">See the Leaderboards</a> <a href="leaderboards/#add-your-score">Add your score</a></p></div>')


def ticker(rows):
    """The newest records we know the day of, in one line that moves (retro.css). The copy makes it go round without a gap."""
    new = [r for mode in ("", "Advanced") for c in COURSES for tee in TEES for r in records(rows, c, tee, mode) if re.fullmatch(r"\d{4}-\d\d-\d\d", r["date"])]
    new = sorted(new, key=lambda r: r["date"], reverse=True)[:8]
    lines = "".join(f'<a href="leaderboards/{COURSES[r["course"]][2]}/#record-history"{{0}}><b>{minus(r["score"])}</b> {html.escape(r["player"])}, {COURSES[r["course"]][3]} {TEE_NAMES[r["tee"]]}{", Advanced" if r["mode"] else ""} <small>{r["date"]}</small></a>' for r in new)
    return (f'<div class="ticker"><strong>Latest records</strong><div><p>{lines.replace("{0}", "")}<span aria-hidden="true">{lines.replace("{0}", " tabindex=-1")}</span></p></div></div>')


def video_total(rows, player):
    boards = [(c, t) for c in list(COURSES)[:12] for t in TEES]
    return minus(sum(min(r["score"] for r in rows if (r["course"], r["tee"], r["mode"], r["player"], r["proof"]) == (c, t, "", player, "Video")) for c, t in boards))


def main():
    if "--fetch" in sys.argv:
        fetch()
    rows = load()
    (OUT / "players").mkdir(parents=True, exist_ok=True)
    for old in (OUT / "players").glob("*.md"):
        old.unlink()
    for name, text in pages(rows).items():
        (OUT / name).write_text(text, encoding="utf-8")
    home = ROOT / "docs/index.md"
    home.write_text(re.sub(r"(?s)(?<=<!-- feature -->).*?(?=<!-- /feature -->)", lambda m: ticker(rows) + feature(rows), home.read_text(encoding="utf-8")), encoding="utf-8")
    with (ROOT / "docs/downloads/leaderboards.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["course", "tee", "mode", "place", "score", "points", "player", "character", "date", "proof", "played on", "notes", "link"])
        for course in [*COURSES, *MINIGOLF]:
            for mode in ("", "Advanced"):
                for tee in TEES if course in COURSES else [""]:
                    for place, r, _ in ranking(rows, course, tee, mode):
                        writer.writerow([course, tee, mode, place, r["score"], r["points"], r["player"], r["character"], r["date"], r["proof"], r["platform"], r["note"],
                                         r["link"].replace("proof/", SITE + "assets/img/proof/", 1) if r["link"].startswith("proof/") else r["link"]])


if __name__ == "__main__":
    main()
