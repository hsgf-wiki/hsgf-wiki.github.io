"""The Leaderboards page: one board per course and tee, from speedrun.com and the scores in data/leaderboard.csv.

Usage: python tools/leaderboard.py [--fetch]

--fetch first downloads the current speedrun.com boards into data/speedrun-boards.csv.
Scores from anywhere else go in data/leaderboard.csv by hand. Each player is listed once per board, with their best score.
Speedrun.com has no points: the ones that a video's title or description gives go in data/video-points.csv.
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
# Best proof first. It decides which score is shown when a player has the same score and points twice.
PROOF = ["Video", "Scorecard", "Record screen", "Sony's ranking", "40UP", "Hiro's leaderboard"]
SONY = "Sony's ranking"
ENOUGH, MOST = 10, 20   # Sony's players are listed until a new score starts after place 10, or up to place 10 if that would take more than 20 rows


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
    known = dict(read("video-points.csv")[1:])
    for row in rows:
        row["points"] = row["points"] or known.get(row["link"], "")
        if row["proof"] not in PROOF:
            raise SystemExit(f"unknown proof: {row}")
    return rows


def ranking(rows, course, tee):
    """[(place, row, the player's best video if the row isn't one)], how many of Sony's players were left out, and at which score.

    Players with the same score are ranked by points. If a source has no points, its players share the place after the ones who have them.
    Sony's saved pages have far more players than fit, so they stop at ENOUGH or MOST. Everyone from the other sources is listed.
    Below the last score that has all of Sony's players, a place would be wrong, so it's None."""
    up = -1 if course in MINIGOLF else 1
    points = lambda r: int(r["points"] or 0)
    rank = lambda r: (up * r["score"], -points(r))
    best, video = {}, {}
    for row in sorted((r for r in rows if (r["course"], r["tee"]) == (course, tee)),
                      key=lambda r: (*rank(r), PROOF.index(r["proof"]), r["date"] or "9", r["player"])):
        best.setdefault(row["player"], row)
        if row["proof"] == "Video":
            video.setdefault(row["player"], row)
    order = list(best.values())
    kept = {r["player"] for r in rows if (r["course"], r["tee"]) == (course, tee) and r["proof"] != SONY}   # always listed
    sony = any(r["proof"] == SONY for r in order)
    scores, ranks = [r["score"] for r in order], [rank(r) for r in order]
    out, last, left = [], None, 0
    for row in order:
        first = scores.index(row["score"]) + 1
        place = ranks.index(rank(row)) + 1
        if sony and last is None and (first > ENOUGH or first > 1 and first - 1 + scores.count(row["score"]) > MOST):
            last = row["score"] if first <= ENOUGH else row["score"] - 1   # the last score with places
        if last is not None and row["score"] != last:
            place = None
        if last is not None and row["proof"] == SONY and row["player"] not in kept and (place is None or place > ENOUGH):
            left += place is not None
            continue
        known = video.get(row["player"])
        out.append((place, row, known if known is not row else None))
    return out, (last, left) if left else None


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
    def line(place, row, video):
        status = [html.escape(x) for x in (row["platform"], row["note"][:1].upper() + row["note"][1:]) if x]
        if video:
            status.append(f"{minus(video['score'])} on video")
        score = f"<td><b>{minus(row['score'])}</b> ({par + row['score']})</td>" if par else ""
        points = f"{int(row['points']):,}" if row["points"] else "" if par else f"<b>{row['score']}</b>"
        return (f'<tr><td>{place or ""}</td><td>{html.escape(row["player"])}</td>{score}<td>{points}</td>'
                f'<td><a href="{html.escape(row["link"])}">{row["proof"]}</a></td><td>{row["date"]}</td><td>{", ".join(status)}</td></tr>')
    head = out.pop()
    top, rest = [x for x in ranked if x[0]], [x for x in ranked if not x[0]]
    out += [head, *(line(*x) for x in top), "</tbody></table>"]
    if more:
        out.append(f"<p>{more[1]} more players had {minus(more[0])} in Sony's rankings.</p>")
    if rest:
        out += [f"<details><summary>{len(rest)} more players</summary>", head, *(line(*x) for x in rest), "</tbody></table></details>"]
    out.append("</div>")
    return "\n".join(out)


def read(name):
    with (ROOT / "data" / name).open(encoding="utf-8") as file:
        return list(csv.reader(file))


def small(title, right, heads, rows):
    return (f'<div class="ranking"><p class="bar"><strong>{title}</strong>{right}</p>\n<table><thead><tr>' + "".join(f"<th>{h and f'<i>{h}</i>'}</th>" for h in heads)
            + "</tr></thead><tbody>" + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in rows) + "</tbody></table></div>")


def advanced(tee):
    """Hiro's Advanced Mode lists of June 14, 2026, with HY3's newer scores: https://x.com/HY3JOJOJO/status/2129192040659558730"""
    heads, *rows = read("advanced-mode.csv")
    rows = [r for r in rows if r[1] == tee]
    lines = [[emblem(r[0]), r[0]] + [f"<b>{x}</b>" for x in r[2:]] for r in rows]
    table = small("Advanced Mode", f'<b class="tee {tee.lower()}">{tee} Tees</b>', ["", "Course"] + heads[2:], lines)
    return table.replace('class="ranking"', 'class="ranking green"') if tee == "Back" else table


def totals():
    """Hiro's leaderboard on June 14, 2026: https://hiro-games.digick.jp/mingol/mg4_Record_260614.htm"""
    return small("Hiro's Leaderboard", "<b>June 14, 2026</b>", ["", "Player", "Total"], [[p, html.escape(n), f"<b>{t}</b>"] for p, n, t in read("hiro-totals.csv")[1:]])


def page(rows):
    boards = []
    for course, (_, par, link) in COURSES.items():
        tabs = "\n\n".join(f'=== "{tee} Tees"\n\n' + "\n".join(f"    {line}" for line in table(rows, course, tee).split("\n")) for tee in TEES)
        boards.append(f"## {course}\n\nPar {par}{' (9 holes)' if par == 27 else ''}. [About this course](../game/courses/{link}.md).\n\n{tabs}")
    minigolf = "\n\n".join(f"### {course}\n\n{table(rows, course, '')}" for course in MINIGOLF)
    text = (ROOT / "data/leaderboard.md").read_text(encoding="utf-8")
    for mark, value in {"PICKER": picker(), "BOARDS": "\n\n".join(boards), "MINIGOLF": minigolf, "ADVANCED": "\n\n".join(f'=== "{t} Tees"\n\n' + "\n".join(f"    {x}" for x in advanced(t).split("\n")) for t in TEES), "TOTALS": totals(), "TOTAL": video_total(rows, "NawidNation")}.items():
        text = text.replace("{{" + mark + "}}", value)
    return text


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
                    writer.writerow([course, tee, place or "", r["score"], r["points"], r["player"], r["date"], r["proof"], r["platform"], r["note"], r["link"]])


if __name__ == "__main__":
    main()
