"""Corrections to the archive's text, and repeats that are told in full on one page only.

The archive's guides are copied as they were released, so a mistake found later is fixed here. sync_archive.py runs
this last. Run it alone (python3 tools/corrections.py) to correct the pages in docs. It can run twice safely.
When the archive's own text is fixed, the old words are gone and the line says so: delete the correction then.
"""
import re
import sys
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs"
D = "guides/discoveries/"
SHOP, SPECIAL, PAL = D + "shop-and-stage-trials", D + "special-rewards", D + "pal-timing"

# Page -> [(heading, its whole new text)]. A section ends at the next heading of any size.
SECTIONS = {
    "guides/unlock-conditions": [("## Stage Trials Give You Courses", """<p class="art">Read from the code and tested in play</p>

<ul>
<li>A Stage Trial opens when your stage progress reaches 100. <a href="../../guides/tournament-prizes/#finish-in-the-top-10-to-open-stage-trials">Top 10 Tournament finishes</a> add to it.
</li>
<li>Passing takes you to the next rank. The first eight trials also give you a course. You own it straight away, without buying it or playing the shop's rounds. If you already own it, you get no course.
</li>
<li>The <a href="../../guides/discoveries/shop-and-stage-trials/#stage-trials-give-you-courses">table of all nine trials</a> has the course, tees, score limit, reward and special rule of each one.
</li></ul>
"""), ("## Courses That Aren't in the Shop", """<p>YOU START WITH Mt. Sakura, Northern Fox, Fujizakura, Samurai and Mini Golf 1.</p>

<p>KAWANA HOTEL G.C. takes 10 rounds that count, on any course. Training and multiplayer don't count. <a href="../../guides/discoveries/special-rewards/#kawana-in-the-code">How the game counts them</a> is on the Special Rewards page.</p>
""")],
    "guides/tournament-prizes": [("## Two Special Rewards", """<p>Mini-golf 2 and Replay Cam C come from meeting a goal, not from the prize draw. Both can also come into stock in the shop: Mini-golf 2 at Major and Replay Cam C at World Star. The goals are with the other <a href="../../guides/discoveries/special-rewards/">special rewards</a>.</p>
""")],
    PAL: [("## The Swing Meter Is 20% Slower in Real Time", """<ul>
<li>The cursor moves the same amount per frame in both versions: +1 step going up, -1 going down, and +0.5 for club kind 13 (0x648DAC, 0x648E50, 0x648E2C; EU 0x657594, 0x657638, 0x657614).
</li>
<li>At 50 frames a second, each step lasts 20 ms instead of 16.7 ms. The European meters have fewer steps to make up for it: 46, 40 and 33 instead of 56, 48 and 40. So a full meter takes almost the same time, 0.92 s instead of 0.93 s.
</li>
<li>With fewer steps, power moves in bigger ones: 2.17% instead of 1.79% on a full meter.
</li>
<li>The impact zones have the same number of frames in both versions, so each one lasts 20% longer in Europe. An exact impact is 1 frame, which is 20 ms instead of 16.7 ms. This fits players' feeling that the PAL version is easier.
</li>
<li><b class="mark maybe">Likely</b>: one meter update per frame (it fits the physics change below).
</li></ul>
""")],
}
RENAMED = {PAL: ("## The Swing Meter Is 20% Slower in Real Time", "## The Impact Zones Last 20% Longer")}

# Course -> the walkthrough video that goes above its holes
WALKTHROUGHS = {
    "aloha-beach-resort": "ttpifayhoGQ",
    "bagpipe-classic": "dCZiZE8Ekhc",
    "blue-lagoon": "1YLz8NqbBng",
    "day-dream": "CG7yuowLYI4",
    "fujizakura": "4iasarbumRc",
    "kawana-hotel": "7UH9HoqjKwQ",
    "mt-sakura": "mrGPm9VpKXA",
    "northern-fox": "cWxyLDLtt-Y",
    "silk-road-classic": "tVB8KcDAjQE",
    "united-forest": "e5itSfx6s-g",
    "western-valley": "P1weyhsZ7to",
    "wild-green": "XqYmTkpOwq0",
}

# (page, old words, new words)
WORDS = [
    # The videos have players now, so their addresses aren't on the page (tools/videos.py).
    ("history/videos", "Note: _Yq9GkelpPI is the cut without the price.", 'Note: "The Golf Commentator" is the cut without the price.'),
    ("history/videos", "## North America\n", """## Tutorials

<p>NawidNation's walkthroughs of all 12 full courses, and how to do a super backspin, hit skull shots and reach HSG Man. Each walkthrough is on its <a href="../../game/courses/">course's page</a> too.</p>

<p><a href="https://www.youtube.com/playlist?list=PL1ohVoAy2GHYtgj4-Q0xOnpvKZXxQO_Yt">https://www.youtube.com/playlist?list=PL1ohVoAy2GHYtgj4-Q0xOnpvKZXxQO_Yt</a></p>

## North America
"""),
    ("history/videos", "These are links to other people's uploads, so some may disappear.", "The ads and trailers are other people's uploads, so some may disappear."),
    ("guides/shot-system", "### Same-Direction Shots\n", """<p>NawidNation shows how to do it:</p>
<p><a href="https://www.youtube.com/watch?v=9Cf_gL12VFw">https://www.youtube.com/watch?v=9Cf_gL12VFw</a></p>

### Same-Direction Shots

<p><a href="https://www.youtube.com/watch?v=jNHID0HeomQ">https://www.youtube.com/watch?v=jNHID0HeomQ</a></p>
"""),
    # Special Rewards takes in the details that Unlock Conditions and Tournament Prizes repeated.
    (SPECIAL, re.compile(r'(on any course \(<b class="mark sure">Tested in play</b>\))\. In the code, a counter.*?"games played" record\.</td>', re.S), r"\1. Training and multiplayer don't count.</td>"),
    (SPECIAL, "Mode 7 is mini-golf (0x662190 saves its hole scores and best totals), and 0x512502 is the round's total. On Mini-golf 1, the rating cutoffs are 200, 161, 120, 81 and 41 (SYSTEM.BIN 0x32B190).",
     "On Mini-golf 1, the rating cutoffs are 200, 161, 120, 81 and 41, so 120 is the third-highest. Mini-golf 2 uses 250, 201, 151, 101 and 51 (SYSTEM.BIN 0x32B190). The game mode number is 7."),
    (SPECIAL, "with a saved chip-in on at least 4 other courses. +772 in each course record is the longest chip-in (0x5643A8- 0x5644B8: holed without the putter, par or better, longer than before; 0x67D8B0).",
     "with a saved chip-in (par or better) on at least 4 other courses. They can be from different rounds. Any hole-out without the putter should count. Which modes save the chip-ins from other courses wasn't fully traced."),
    (SPECIAL, "<p>MOCHI (not in mode 4 or 7)", """## Kawana in the Code

<ul>
<li>If you don't own Kawana, a games counter (0x51BEA4) needs to be at least 9 when the round's rewards are checked (GAME.BIN 0x67CF38-0x67CF74).
</li>
<li><b class="mark maybe">Likely</b> each round is only added afterwards, back at the menu, so the 10th round is the first one checked at 9. The only +1 found is in the menu code (OFFMN.BIN 0x5827F0-0x58284C). What calls it wasn't traced.
</li>
<li>Game types 0, 1, 2 and 4-7 add 1 (OFFMN.BIN 0x5BEF70): Tournament, Stage Trial, VS, the par 3 game (Samurai), mini-golf (types 5 and 6) and type 7 (<b class="mark open">Open</b>). Game types and game modes are numbered separately, so type 7 isn't mode 7, which is mini-golf. The names come from the menu order and help text.
</li>
<li>In a save checked before and after one VS win, the counter went from 4 to 5.
</li>
<li><b class="mark maybe">Likely</b> it's the "Total number of Tournament/VS/Mini-golf games played" record. It fits, but wasn't traced.
</li></ul>

## Mochi

<p>MOCHI (not in mode 4 or 7)"""),
    (SPECIAL, "<p>What the rules mean</p>", "## What the Rules Mean\n"),
    ("guides/unlock-conditions", "<li>What game type 7 is.\n", '<li>What <a href="../../guides/discoveries/special-rewards/#kawana-in-the-code">game type 7</a> is.\n'),
    ("guides/hsg-rank", "What it is isn't known.\n", "What it is isn't known. It isn't minigolf, which is types 5 and 6.\n"),
    # Shop page: two facts that only Unlock Conditions had.
    (SHOP, '"Limit" is the highest score that passes,', 'You need stage progress of 100 to open one, and trials 5-9 use the back tees. Kawana isn\'t used for any of them. "Limit" is the highest score that passes,'),
    (SHOP, "Mochi's reward (section", "Mochi's reward (see"),
    (SHOP, "The shot physics session matched every row by its kind and item number, and fixed three more names: id 14 is the Straight Ball, 15 the Sidespin Ball and 28 Mini-golf 2. A second check for this file found that all 84 priced rows match the fixed CSV.",
     "Every row was matched by its kind and item number, which fixed three more names: id 14 is the Straight Ball, 15 the Sidespin Ball and 28 Mini-golf 2. A second check found that all 84 priced rows match the fixed CSV."),
    (SHOP, "(0x648978-0x6489A0, found by the shot physics session and checked for this file)", "(0x648978-0x6489A0)"),
    (SHOP, "<p>In the code (the course rewards were found by the shot physics session, then checked for this file):</p>", "<p>In the code:</p>"),
    # Wrong or out of date
    ("history/legacy", "in the North American and European versions.<br>\nNote: Also on the USA disc. Fan wikis", "in the North American, European and Korean versions.<br>\nNote: Checked on the discs. Fan wikis"),
    ("history/legacy", "is a caddie in the Japanese and European versions. (unconfirmed)<br>\nNote: Wikipedia only.<br>", "is a caddie in the Japanese, European and Korean versions.<br>\nNote: Checked on the discs.<br>"),
    ("history/legacy", "Best All Courses time on 2026-12-24: 1:29:26", "Best All Courses time on 2026-12-30: 1:29:26"),
    ("history/records", "checked on December 29, 2026", "checked on December 30, 2026"),
    (D + "japanese-national-tournament", '" in this folder has one', '" has one'),
    (D + "ai-shots-and-the-grid", "That session also retested", "That test also covered"),
    ("history/timeline", "Second budget edition (Japanese Wikipedia only)", 'Second budget edition, <a href="../../history/box-art/#serials-and-barcodes">SCPS-19319</a>'),
    ("history/timeline", """### Not Known

<p class="line" style="margin-left:1em">When online play ended in North America.</p>

## About the June 30, 2008 Date
""", """## When North America's Online Play Ended

<p>Most likely between April 21 and May 17, 2008. It comes from posts by players, because we found no announcement for North America.</p>
<ul>
<li><a href="https://gamefaqs.gamespot.com/boards/919159-hot-shots-golf-fore/42641565">April 21, 2008</a>: a player had just finished an online tournament.
</li>
<li><a href="https://gamefaqs.gamespot.com/boards/919159-hot-shots-golf-fore/43163366">May 17, 2008</a>: another couldn't connect. Two days later, somebody with the same error said the North American server was dead, but the European one still worked.
</li>
<li><a href="https://gamefaqs.gamespot.com/boards/919159-hot-shots-golf-fore/52772565">December 2009</a>: a player remembered the servers closing once <em>Hot Shots Golf: Out of Bounds</em> was out.
</li></ul>
"""),
    ("history/timeline", "The American servers may have closed the same day, but we found no proof.", "The posts above say the American server was already down by then."),
    ("history/timeline", "<tr><td>Jun 30</td><td>Europe</td>", '<tr><td>Apr-May</td><td>USA</td><td>Online play ends, <a href="#when-north-americas-online-play-ended">according to players</a></td></tr>\n<tr><td>Jun 30</td><td>Europe</td>'),
    (D + "developer-menu", "Whether this reset is in the manual or on other sites wasn't checked.", "The reset is in the American manual."),
    (D + "ai-score-plan", " The cheat isn't included in this folder.", ""),
    ("guides/save-file-format", "It isn't known if you can beat them on Hard.", "A player says you can't play against Hard versions of them."),
    ("guides/hsg-rank", "Whether you can play them on Hard isn't known.", "A player says you can't play against Hard versions of them."),
    ("guides/unlock-conditions", "Whether you can play either on Hard isn't known.", "A player says you can't play against Hard versions of them."),
    # The Big Cup is what the bigger cup setting is called
    ("guides/shot-system", "If the game value at 0x51BCE4 is on, the radius is 1.857 times bigger (13 cm).", "If the game value at 0x51BCE4 is on, the radius is 1.857 times bigger (13 cm). This is the Big Cup rule."),
    # Version differences
    ("guides/version-differences", "<li>Japan has two ending movies. The others have one.\n</li>", ""),
    ("guides/version-differences", "Both are promotional videos for Minna no Golf Online. They show its lobbies, chat and tournaments, and the equipment and fees needed to play.", 'Both are <a href="../../game/cutscenes/#minna-no-golf-online-promos">promotional videos for Minna no Golf Online</a>.'),
    # Japan's National Tournament
    (D + "japanese-national-tournament", "Players registered on the official site, got entry passwords there, then typed the game's RESULT password into the site for the rankings (from a 2006 mixi thread). The site is gone, so the mode looks empty now.",
     'Players got entry passwords from Sony\'s site, mingol.net, then typed the game\'s RESULT password into it for the rankings. The site is gone, so the mode looks empty now. <a href="../../../history/national-tournaments/">National Tournaments</a> lists all 135 that Sony ran.'),
    (D + "japanese-national-tournament", "<li>No original password was found online, but the keyboard screen names Sony's site, mingol.net.\n", "<li>No original password was found online. The keyboard screen names Sony's site, mingol.net.\n"),
    (D + "japanese-national-tournament", "none has been tried in the game (<b class=\"mark maybe\">Untested</b>).", "none of these has been tried in the game (<b class=\"mark maybe\">Untested</b>)."),
    # Words that only made sense in the archive or to us
    ("guides/unlock-conditions", "A project co-owner reports that these unlock rules all work in the game (2026-12-02).", "All of these unlock rules were tested in play (2026-12-02)."),
    ("guides/tournament-prizes", "A project co-owner reports that these rules work in the game (2026-12-02).", "These rules were tested in play (2026-12-02)."),
    (D + "open-questions", "a project co-owner reported that it works in the game", "somebody tried it, and it works in the game"),
    (D + "open-questions", "nobody has tried it in the game for this archive yet", "we don't know of anyone who has tried it in the game"),
    ("guides/early-builds", '"SCUS-97401_235155D7.pnach" in this folder opens them all.', 'The <a href="../../codes/">alpha\'s cheat file</a>, SCUS-97401_235155D7.pnach, opens them all.'),
    ("guides/shot-system", " An earlier version of this file wrongly said the cursor stops or turns back when you set the power.", ""),
    ("guides/shot-system", "<li>An earlier version of this file called the lift push the sidespin curve. That was a mistake.\n</li>", ""),
    ("guides/shot-system", "An earlier version of this file guessed they were trajectory, but Louise and Ratchet have the same four values.", "They aren't trajectory: Louise and Ratchet have the same four values."),
    (SHOP, " (An earlier version said normal and mirrored, which was wrong. The menu saves", " (The menu saves"),
    (D + "developer-menu", "CORRECTION: an earlier version of this file mixed up the course and main pages. It also said 0x6CD961 needs the master switch. In fact, round setup", "Round setup"),
    (D + "developer-menu", "The shot physics session says 4 is", "4 is"),
    (D + "developer-menu", "wasn't reread for this file", "wasn't reread"),
    (D + "developer-menu", "The shot physics session found that the Japanese", "The Japanese"),
    (D + "ai-shots-and-the-grid", "(by the shot physics session) ", ""),
    (D + "ai-shots-and-the-grid", " by the shot physics session", ""),
    (D + "ai-shots-and-the-grid", "The shot physics session found that the ground", "The ground"),
    (D + "ai-shots-and-the-grid", "The other session's search for", "Another search for"),
    (D + "ai-shots-and-the-grid", "The other session also found the wind", "Another test found the wind"),
    (D + "ai-shots-and-the-grid", "The other session's no-spin", "Another no-spin"),
]


def titles(text):
    """Page names in place of file names and section numbers: "section 4", "shot system.txt"."""
    import discoveries
    from titles import title_case
    name = {n: title_case(t) for n, t, _ in discoveries.TOPICS.values()} | {
        "tournament-prizes": "Tournament Prizes", "discoveries": "Discoveries", "hsg-rank": "HSG Rank", "shot-system": "Shot System",
        "save-file-format": "Save File Format", "caddie-dialogue-trees": "Caddie Dialogue Trees", "beta-differences": "Beta Differences",
        "passwords": "Passwords", "credits": "Credits", "videos": "Videos", "wind-guide": "Wind Guide", "unlock-conditions": "Unlock Conditions"}
    name = {"timeline": "Timeline", "critic-reviews": "Critic Reviews", "golfers": "Golfers"} | name
    text = text.replace("</a>-<a", "</a> to <a")
    link = r'<a href="([^"]*/([a-z0-9-]+)/)">'
    text = re.sub(rf'[Ss]ection \d+ of {link}discoveries\.txt</a>', lambda m: f'<a href="{m[1]}">{name[m[2]]}</a>', text)
    text = re.sub(rf'(?:13-info\\)?("?){link}[a-z][a-z ]*\.txt</a>\1', lambda m: f'<a href="{m[2]}">{name[m[3]]}</a>', text)
    text = re.sub(r"(</a>) in 15-history", r"\1", text)
    text = text.replace('discoveries/">Discoveries</a>, section 1.', 'discoveries/afgsha/">AFGSHA</a>.')
    text = re.sub(rf"\bsections? {link}\d+</a>'s", lambda m: f'<a href="{m[1]}">{name[m[2]]}</a>:', text)
    return re.sub(rf"(?:\b[Ss]ections? )?{link}\d+</a>", lambda m: f'<a href="{m[1]}">{name[m[2]]}</a>', text)

for course, video in WALKTHROUGHS.items():
    more = (" Hole 10 has its own tutorial.", "\n<https://www.youtube.com/watch?v=k0D0imCfNC0>") if course == "silk-road-classic" else ("", "")
    WORDS.append((f"game/courses/{course}", "## Holes\n", f"## Walkthrough\n\nNawidNation's guide to the whole course.{more[0]}\n\n<https://www.youtube.com/watch?v={video}>{more[1]}\n\n## Holes\n"))


def apply(page, text, quiet=False):
    page = page.removesuffix(".md")
    for heading, new in SECTIONS.get(page, []):
        text, count = re.subn(rf"(?m)^{re.escape(heading)}\n.*?(?=^##+ |\Z)", lambda m: f"{heading}\n\n{new}\n", text, flags=re.S | re.M)
        if not count and not (page in RENAMED and RENAMED[page][1] in text):
            print(f"corrections: {page} has no {heading!r} any more")
    if page in RENAMED:
        text = text.replace(*RENAMED[page])
    for where, old, new in WORDS:
        if where != page:
            continue
        if isinstance(old, re.Pattern):
            text, count = old.subn(new, text)
        else:
            count = 0 if new and old in new and new in text else text.count(old)
            text = text.replace(old, new) if count else text
        if not count and not quiet:
            print(f"corrections: {page} no longer says {str(old)[:70]!r}")
    if page.startswith(("guides/", "history/")):
        text = text.replace(" (the user's report, 2026-12-02)", " (2026-12-02)")
        text = titles(text)
    return text


if __name__ == "__main__":
    for path in sorted(DOCS.rglob("*.md")):
        old = path.read_text(encoding="utf-8")
        new = apply(path.relative_to(DOCS).as_posix(), old, "-q" in sys.argv)
        if new != old:
            path.write_text(new, encoding="utf-8")
            print("corrected", path.relative_to(DOCS))
