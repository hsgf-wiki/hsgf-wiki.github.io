"""The Leaderboards page: one board per course and tee, from speedrun.com and the scores in data/leaderboard.csv.

Usage: python tools/leaderboard.py [--fetch]

--fetch first downloads the current speedrun.com boards into data/speedrun-boards.csv.
Scores from anywhere else go in data/leaderboard.csv by hand. Each player is listed once per board, with their best score.
"""
import csv
import html
import json
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILES = {"other": ROOT / "data/leaderboard.csv", "speedrun": ROOT / "data/speedrun-boards.csv"}
API = "https://www.speedrun.com/api/v1/"
GAME, SCORE_ATTACK, TEE = "pdv7mkdw", "9d8z9mwd", "p85y365l"
TEES = {"Front": "le2em7kl", "Back": "q5v2gj2l"}
# name on the page -> (speedrun.com level, par, wiki page)
COURSES = {
    "Mt. Sakura": ("ewp7gklw", 72, "mt-sakura"), "Aloha Beach": ("y9m5lkld", 72, "aloha-beach-resort"),
    "Western Valley": ("4958yl29", 72, "western-valley"), "Bagpipe": ("rdq1g5m9", 72, "bagpipe-classic"),
    "United Forest": ("5d73lz59", 72, "united-forest"), "Northern Fox": ("kwje31r9", 72, "northern-fox"),
    "Day Dream": ("owo2lqvd", 72, "day-dream"), "Wild Green": ("xd1568qw", 72, "wild-green"),
    "Silk Road": ("ewpqe0l9", 72, "silk-road-classic"), "Blue Lagoon": ("y9mpy1l9", 72, "blue-lagoon"),
    "Fujizakura": ("5wkr8159", 71, "fujizakura"), "Kawana Hotel": ("592o3ngd", 71, "kawana-hotel"),
    "Samurai Golf Club": ("n93xnj29", 27, "samurai-golf-club"),
}
MINIGOLF = {"Mini Golf 1": "9kv1q63k", "Mini Golf 2": "9d8zoewd"}
# Best proof first. It decides which score is shown when a player has the same one twice.
PROOF = ["Video", "Scorecard", "Record screen", "Sony's ranking", "40UP", "Hiro's leaderboard"]
ENOUGH, MOST = 10, 20   # whole groups of tied scores are listed until there are 10 rows, but never more than 20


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
    for course, (level, par, _) in COURSES.items():
        for tee, value in TEES.items():
            for run in board(f"leaderboards/{GAME}/level/{level}/{SCORE_ATTACK}?var-{TEE}={value}&embed=players"):
                rows.append({"course": course, "tee": tee, **run, "score": run["score"] - par})
    for course, category in MINIGOLF.items():
        rows += [{"course": course, "tee": "", **run} for run in board(f"leaderboards/{GAME}/category/{category}?embed=players")]
    with FILES["speedrun"].open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def load():
    rows = []
    for path in (FILES["speedrun"], FILES["other"]):
        with path.open(encoding="utf-8") as file:
            rows += [{"platform": "", "points": "", **row, "score": int(row["score"])} for row in csv.DictReader(file)]
    for row in rows:
        if row["proof"] not in PROOF:
            raise SystemExit(f"unknown proof: {row}")
    return rows


def ranking(rows, course, tee):
    """[(place, row, the player's best video if the row isn't one)], and the group of tied scores that was cut, if any."""
    up = -1 if course in MINIGOLF else 1
    best, video = {}, {}
    for row in sorted((r for r in rows if (r["course"], r["tee"]) == (course, tee)),
                      key=lambda r: (up * r["score"], PROOF.index(r["proof"]), -int(r["points"] or 0), r["date"] or "9", r["player"])):
        best.setdefault(row["player"], row)
        if row["proof"] == "Video":
            video.setdefault(row["player"], row)
    order = list(best.values())
    scores = [r["score"] for r in order]
    out, more = [], None
    for row in order:
        place = scores.index(row["score"]) + 1
        if place > ENOUGH:
            break
        if place - 1 + scores.count(row["score"]) > MOST and place > 1:
            left = [r for r in order if r["score"] == row["score"]]
            shown = [r for r in left if r["proof"] != "Sony's ranking"]
            out += [(place, r, video.get(r["player"])) for r in shown]
            more = (row["score"], len(left) - len(shown))
            break
        out.append((place, row, video.get(row["player"])))
    return [(p, r, v if v and v is not r else None) for p, r, v in out], more


def minus(score):
    return f"{score:+d}" if score else "E"


def picker():
    """The course list from the game's online rankings."""
    return '<div class="ranking picker"><p class="bar"><b>Select Course</b></p><div>' + "".join(
        f'<a href="#{slug(course)}">{emblem(course)}<b>{course}</b></a>' for course in list(COURSES)[:12]) + "</div></div>"


def slug(course):
    return course.lower().replace(".", "").replace(" ", "-")


def emblem(course):
    return f'<img src="../../assets/img/emblems/{COURSES[course][2]}.webp" alt="" width="40" height="28">' if course in list(COURSES)[:12] else ""


def table(rows, course, tee):
    """One board as HTML, laid out like the game's online ranking screen."""
    par = COURSES[course][1] if course in COURSES else None
    ranked, more = ranking(rows, course, tee)
    right = f'<b class="tee {tee.lower()}">{tee} Tees</b>' if tee else ""
    out = [f'<div class="ranking{" green" if tee == "Back" else ""}"><p class="bar">{emblem(course)}<strong>{course}</strong>{right}</p>',
           "<table><thead><tr><th></th><th><i>Player</i></th>" + ("<th><i>Score</i></th>" if par else "")
           + "<th><i>Points</i></th><th><i>Proof</i></th><th><i>Date</i></th><th><i>Status</i></th></tr></thead><tbody>"]
    for place, row, video in ranked:
        status = [html.escape(x) for x in (row["platform"], row["note"][:1].upper() + row["note"][1:]) if x]
        if video:
            status.append(f"{minus(video['score'])} on video")
        score = f"<td><b>{minus(row['score'])}</b> ({par + row['score']})</td>" if par else ""
        points = f"{int(row['points']):,}" if row["points"] else "" if par else f"<b>{row['score']}</b>"
        out.append(f'<tr><td>{place}</td><td>{html.escape(row["player"])}</td>{score}<td>{points}</td>'
                   f'<td><a href="{html.escape(row["link"])}">{row["proof"]}</a></td><td>{row["date"]}</td><td>{", ".join(status)}</td></tr>')
    out.append("</tbody></table>" + (f"<p>{more[1]} more players had {minus(more[0])} in Sony's rankings.</p>" if more else "") + "</div>")
    return "\n".join(out)


def advanced():
    """HY3's Advanced Mode record screens, December 5, 2026: https://x.com/HY3JOJOJO/status/2129192040659558730"""
    front = [27, 25, 24, 23, 23, 24, 21, 24, 23, 24, 23, 24]
    back = [25, 24, 24, 22, 21, 23, 21, 23, 22, 22, 23, 23]
    return ('<div class="ranking"><p class="bar"><strong>HY3</strong></p>\n<table><thead><tr><th></th><th><i>Course</i></th><th><i>Front</i></th><th><i>Back</i></th></tr></thead><tbody>'
            + "".join(f"<tr><td>{emblem(c)}</td><td>{c}</td><td><b>-{f}</b></td><td><b>-{b}</b></td></tr>" for c, f, b in zip(COURSES, front, back)) + "</tbody></table></div>")


def page(rows):
    boards = []
    for course, (_, par, link) in COURSES.items():
        tabs = "\n\n".join(f'=== "{tee} Tees"\n\n' + "\n".join(f"    {line}" for line in table(rows, course, tee).split("\n")) for tee in TEES)
        boards.append(f"## {course}\n\nPar {par}{' (9 holes)' if par == 27 else ''}. [About this course](../game/courses/{link}.md).\n\n{tabs}")
    minigolf = "\n\n".join(f"### {course}\n\n{table(rows, course, '')}" for course in MINIGOLF)
    text = (ROOT / "data/leaderboard.md").read_text(encoding="utf-8")
    for mark, value in {"PICKER": picker(), "BOARDS": "\n\n".join(boards), "MINIGOLF": minigolf, "ADVANCED": advanced()}.items():
        text = text.replace("{{" + mark + "}}", value)
    return text


def summary(rows):
    """The Best Scores table on Records: the best score on every course, and the best one on video."""
    out = ["| Course | Tees | Best score | Best on video |", "| --- | --- | --- | --- |"]
    for course in COURSES:
        for tee in TEES:
            ranked, _ = ranking(rows, course, tee)
            top = [r for p, r, _ in ranked if p == 1]
            videos = sorted((r for r in rows if (r["course"], r["tee"], r["proof"]) == (course, tee, "Video")), key=lambda r: (r["score"], r["date"]))
            first = []
            for r in videos:
                if r["score"] == videos[0]["score"]:
                    first.append(r)

            def names(group):
                return ", ".join(f"[{html.escape(r['player']).replace('_', chr(92) + '_')}]({r['link']})" for r in group[:3]) + (f" and {len(group) - 3} more" if len(group) > 3 else "")
            out.append(f"| {course} | {tee} | **{minus(top[0]['score'])}** {names(top)} | **{minus(first[0]['score'])}** {names(first)} |")
    return "\n".join(out)


def video_total(rows, player):
    boards = [(c, t) for c in list(COURSES)[:12] for t in TEES]
    return minus(sum(min(r["score"] for r in rows if (r["course"], r["tee"], r["player"], r["proof"]) == (c, t, player, "Video")) for c, t in boards))


def main():
    if "--fetch" in sys.argv:
        fetch()
    rows = load()
    (ROOT / "docs/history/leaderboards.md").write_text(page(rows), encoding="utf-8")
    with (ROOT / "docs/downloads/leaderboards.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["course", "tee", "place", "score", "points", "player", "date", "proof", "played on", "notes", "link"])
        for course in [*COURSES, *MINIGOLF]:
            for tee in TEES if course in COURSES else [""]:
                for place, r, _ in ranking(rows, course, tee)[0]:
                    writer.writerow([course, tee, place, r["score"], r["points"], r["player"], r["date"], r["proof"], r["platform"], r["note"], r["link"]])


if __name__ == "__main__":
    main()
