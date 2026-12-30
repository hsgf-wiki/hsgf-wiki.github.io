"""The Leaderboards: a menu page and one page per course, from speedrun.com and the scores in data/leaderboard.csv.

Usage: python tools/leaderboard.py [--fetch]

--fetch first downloads the current speedrun.com boards into data/speedrun-boards.csv.
Scores from anywhere else go in data/leaderboard.csv by hand. Each player is listed once per board, with their best score.
Speedrun.com doesn't list points, characters or Advanced Mode: what its videos show goes in data/run-details.csv.
"""
import collections
import csv
import html
import json
import re
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILES = {"other": ROOT / "data/leaderboard.csv", "speedrun": ROOT / "data/speedrun-boards.csv"}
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
SAME = {"K": "K_", "puni_9140": "ぷに (puni_9140)", "ぷに (Puni)": "ぷに (puni_9140)"}   # one player under two names
# The order of the pictures in assets/img/misc/heads.webp: Minna no Golf 4's golfers, then the American game's
HEADS = ("Aya Kazuma Purin Musashi Sakura Garuda Bronson Doggie Marion Falcon Nina Z Suzuki Hitomi Sylvia Leila Cougar Vader Nanako Gonzou Shark Gloria Rin Rose "
         "Phoebe Mike Emma Sam Misaki Brad Chaos Regis Maya - Renee - Mel Allan Tiffany Kamala Toni T-Bone Lin Louise Zeus Hubert Ratchet Jak").split()
# The icons players picked for Hiro's leaderboard
ICONS = {"HY3": "Vader", "ラセツ (Rasetsu)": "Leila", "うえさん (Uesan)": "Rose", "あい (Ai)": "Gloria", "K_": "Rose", "ぷに (puni_9140)": "Aya", "あおずきん (Aozukin)": "Sakura",
         "ゆき (Yuki)": "Sylvia", "RYO": "Rose", "アマデウス (Amadeus)": "Z", "ひろうち９２ｔ (Hiro)": "Purin", "むーち (Muuchi)": "Sakura", "もっぴー (Moppii)": "Gloria",
         "しゅんY12 (Shun Y12)": "Cougar", "紅蓮": "Falcon", "ナカケンカイザー (Nakaken Kaiser)": "Rose"}


def board(url):
    request = urllib.request.Request(API + url, headers={"User-Agent": "hsgf-wiki"})
    data = json.load(urllib.request.urlopen(request, timeout=30))["data"]
    time.sleep(0.7)
    names = {p.get("id"): p["names"]["international"] for p in data["players"]["data"] if "names" in p}
    for place in data["runs"]:
        run = place["run"]
        who = run["players"][0]
        yield {"score": round(run["times"]["primary_t"] * 1000), "player": who.get("name") or names[who["id"]], "date": run["date"],
               "proof": "Video", "note": "", "platform": "Emulator" if run["system"]["emulated"] else "Console", "link": run["weblink"]}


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


def load():
    rows = []
    for path in (FILES["speedrun"], FILES["other"]):
        with path.open(encoding="utf-8") as file:
            rows += [{"platform": "", "points": "", "mode": "", "character": "", **row, "score": int(row["score"])} for row in csv.DictReader(file)]
    details = {link: rest for link, *rest in read("run-details.csv")[1:]}
    # Most national tournaments had one golfer for everyone.
    text = (ROOT / "docs/history/national-tournaments.md").read_text(encoding="utf-8")
    text = text[text.index("## Official Tournaments"):text.index("## Unofficial Tournaments")]
    golfer = {m[1]: m[2] for m in re.finditer(r"^\| (\d+) \|(?:[^|]*\|){4} ([^|]*) \|", text, re.M)}
    played = collections.defaultdict(collections.Counter)
    for row in rows:
        if row["proof"] not in PROOF:
            raise SystemExit(f"unknown proof: {row}")
        row["player"] = SAME.get(row["player"], row["player"])
        for key, value in zip(("points", "character", "mode"), details.get(row["link"], ())):
            row[key] = row[key] or value
        number = re.match(r"(\d+)\w\w national tournament", row["note"])
        if number and not row["character"] and golfer.get(number[1]) in HEADS:
            row["character"] = golfer[number[1]]
        if row["character"] and row["proof"] == "Video":
            played[row["player"]][row["character"]] += 1
    for row in rows:
        usual = played[row["player"]].most_common(1)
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


def picker():
    """The course list from the game's online rankings."""
    menu = "".join(f'<a href="{COURSES[c][2]}/">{emblem(c, "../")}<b>{COURSES[c][3]}</b></a>' for c in list(COURSES)[:12])
    more = "".join(f'<a href="{link}/"><b>{name}</b></a>' for link, name in (("samurai-golf-club", "Samurai G.C."), ("mini-golf", "Mini Golf")))
    return ('<div class="ranking picker"><p class="top">HSGF! Rankings Top 100</p><p class="bar"><b>Current Rankings</b></p>'
            f"<div>{menu}</div><div class=\"more\">{more}</div></div>")


def head(name):
    if not name:
        return ""
    i = HEADS.index(name)
    return f'<i class="head" title="{name}" role="img" aria-label="{name}" style="--x:{i % 8};--y:{i // 8}"></i>'


def table(rows, course, tee, mode=""):
    """One board as HTML, laid out like the game's online ranking screen."""
    par = course in COURSES
    right = f'<b class="tee {tee.lower()}">{TEE_NAMES[tee]}</b>' if tee else ""
    out = [f'<div class="ranking{" green" if tee == "Back" else ""}"><p class="bar"><strong>{COURSES[course][3] if par else course}</strong>{right}</p>',
           '<table><thead><tr><th></th><th class="p"><i>Player</i></th>' + ('<th class="s"><i>Score</i></th>' if par else "")
           + '<th class="t"><i>Points</i></th><th></th><th class="u"><i>Status</i></th><th><i>Date</i></th><th><i>Proof</i></th></tr></thead><tbody>']
    for place, row, video in ranking(rows, course, tee, mode):
        status = [html.escape(x) for x in (row["platform"], row["note"][:1].upper() + row["note"][1:]) if x]
        if video:
            status.append(f"player has {minus(video['score']) if par else video['score']} on video")
        text = ", ".join(status)
        score = f'<td class="n s">{minus(row["score"])}</td>' if par else ""
        out.append(f'<tr><td class="n">{place}</td><td class="p">{html.escape(row["player"])}</td>{score}<td class="n t">{row["points"] if par else row["score"]}</td>'
                   f'<td class="h">{head(row["character"])}</td><td class="u">{text[:1].upper() + text[1:]}</td><td class="d">{row["date"]}</td>'
                   f'<td><a href="{html.escape(row["link"])}">{row["proof"]}</a></td></tr>')
    return "\n".join([*out, "</tbody></table></div>"])


def totals():
    """Hiro's leaderboard on June 14, 2026: https://hiro-games.digick.jp/mingol/mg4_Record_260614.htm"""
    names = {"K": "K_", "ぷに (Puni)": "ぷに (puni_9140)"}
    lines = "".join(f'<tr><td class="n">{place}</td><td class="p">{html.escape(name)}</td><td class="n s">{total}</td><td class="h">{head(ICONS.get(names.get(name, name), ""))}</td></tr>'
                    for place, name, total in read("hiro-totals.csv")[1:])
    return ('<div class="ranking"><p class="bar"><strong>Hiro\'s Leaderboard</strong><b>June 14, 2026</b></p>\n<table><thead><tr><th></th><th class="p"><i>Player</i></th>'
            f'<th class="s"><i>Total</i></th><th></th></tr></thead><tbody>{lines}</tbody></table></div>')


def tab(name, *boards):
    return f'=== "{name}"\n\n' + "\n\n".join("\n".join(f"    {line}" for line in board.split("\n")) for board in boards)


def pages(rows):
    """{file name: text}"""
    out = {}
    for course, (_, par, link, name) in COURSES.items():
        tabs = [tab(TEE_NAMES[tee], table(rows, course, tee)) for tee in TEES]
        if any(r["course"] == course and r["mode"] for r in rows):
            tabs.append(tab("Advanced Mode", *(table(rows, course, tee, "Advanced") for tee in TEES)))
        out[f"{link}.md"] = (f"# {name}\n\nPar {par}{' for 9 holes' if par == 27 else ''}. [About this course](../game/courses/{link}.md). [How to read the boards](index.md#how-to-read-them).\n\n"
                             + "\n\n".join(tabs) + "\n")
    out["mini-golf.md"] = ("# Mini Golf\n\nHigher is better here. [How to read the boards](index.md#how-to-read-them).\n\n" + "\n\n".join(
        f"## {course}\n\n[About this course](../game/courses/{course.lower().replace(' ', '-')}.md).\n\n{table(rows, course, '')}" for course in MINIGOLF) + "\n")
    text = (ROOT / "data/leaderboard.md").read_text(encoding="utf-8")
    for mark, value in {"PICKER": picker(), "TOTALS": totals(), "TOTAL": video_total(rows, "NawidNation")}.items():
        text = text.replace("{{" + mark + "}}", value)
    out["index.md"] = text
    return out


def video_total(rows, player):
    boards = [(c, t) for c in list(COURSES)[:12] for t in TEES]
    return minus(sum(min(r["score"] for r in rows if (r["course"], r["tee"], r["mode"], r["player"], r["proof"]) == (c, t, "", player, "Video")) for c, t in boards))


def main():
    if "--fetch" in sys.argv:
        fetch()
    rows = load()
    OUT.mkdir(exist_ok=True)
    for name, text in pages(rows).items():
        (OUT / name).write_text(text, encoding="utf-8")
    with (ROOT / "docs/downloads/leaderboards.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["course", "tee", "mode", "place", "score", "points", "player", "character", "date", "proof", "played on", "notes", "link"])
        for course in [*COURSES, *MINIGOLF]:
            for mode in ("", "Advanced"):
                for tee in TEES if course in COURSES else [""]:
                    for place, r, _ in ranking(rows, course, tee, mode):
                        writer.writerow([course, tee, mode, place, r["score"], r["points"], r["player"], r["character"], r["date"], r["proof"], r["platform"], r["note"], r["link"]])


if __name__ == "__main__":
    main()
