"""mkdocs hook: every YouTube link gets a player under it, except on the Leaderboards and the golfers' boards, where links are proof.

The player is a picture until it's clicked (tables.js), so pages with many videos stay fast. A link that's only an address turns into the player.
Titles and years are in data/videos.csv. The year is when an ad or feature came out, or when any other video was uploaded.
"""
import csv
import html
import re
from pathlib import Path

VIDEOS = {row["video"]: row for row in csv.DictReader((Path(__file__).resolve().parent.parent / "data/videos.csv").open(encoding="utf-8"))}
SKIP = "leaderboards/", "game/golfers/"
LINK = re.compile(r'(?:<br ?/?>\s*)?<a\b[^>]*?\bhref="(https://(?:www\.youtube\.com/(?:watch\?v=|playlist\?list=)|youtu\.be/)([\w-]+))"[^>]*>(.*?)</a>', re.S)


def player(link, video):
    row = VIDEOS.get(video, {"title": "Watch the video", "year": ""})
    picture = row.get("picture") or video
    year = f' <span class="year">({row["year"]})</span>' if row["year"] else ""
    return (f'<a class="video" href="{link}" data-video="{video}"><span class="screen"><img src="https://i.ytimg.com/vi/{picture}/hqdefault.jpg" alt="" loading="lazy"></span>'
            f'<span class="name">{html.escape(row["title"])}{year}</span></a>')


def on_page_content(text, page, config, files):
    if page.file.src_uri.startswith(SKIP):
        return text
    out, start, waiting = [], 0, []

    def close(until):
        """Put the waiting players at the end of the paragraph or list item they're from."""
        nonlocal start
        while waiting and (end := re.compile(r"</p>|</li>").search(text, start, until)):
            out.append(text[start:end.start()])
            videos = f'<div class="videos">{"".join(waiting)}</div>'
            out.append(end[0] + "\n" + videos if end[0] == "</p>" else videos + end[0])
            waiting.clear()
            start = end.end()

    for match in LINK.finditer(text):
        close(match.start())
        bare = match[3].strip().startswith("http")
        out.append(text[start:match.start() if bare else match.end()])
        start = match.end()
        waiting.append(player(match[1], match[2]))
    close(len(text))
    out.append(text[start:])
    text = "".join(out)
    text = re.sub(r"<p[^>]*>\s*</p>\s*(?=<div class=\"videos\">)", "", text)
    return re.sub(r'</a></div>\s*<div class="videos">(?=<a class="video")', "</a>", text)   # videos next to each other share a row
