"""Discoveries: a page of quick answers, plus one page for each numbered section of discoveries.txt.

The section text is converted as it is. The quick answers are written here, and each one names a
phrase that must still be in the archive's text, so an answer can't outlive the finding behind it.
"""
import html
import re

from titles import title_case

HOME = "guides/discoveries"
# Section number -> (page name, title, group)
TOPICS = {
    1: ("afgsha", "AFGSHA, the unlock-everything name", "Secrets and unlocks"),
    2: ("prizes", "Tournament prizes", "Secrets and unlocks"),
    3: ("special-rewards", "Special rewards, Mochi and capsules", "Secrets and unlocks"),
    4: ("shop-and-stage-trials", "Shop, Stage Trials and course awards", "Secrets and unlocks"),
    5: ("beginners-and-everybodys-clubs", "Beginners and Everybody's Clubs", "Secrets and unlocks"),
    6: ("password-search", "The search for more passwords", "Secrets and unlocks"),
    14: ("points", "Points and water bounces", "Playing better"),
    15: ("pin-flag-and-homing-shots", "Pin, flag, rising and homing shots", "Playing better"),
    10: ("near-hole-voice-line", "The near-hole voice line", "Playing better"),
    13: ("shot-cameras", "Shot cameras", "Playing better"),
    11: ("caddies-and-costumes", "Do caddies or costumes help?", "Playing better"),
    9: ("ai-shots-and-the-grid", "AI shots, the grid, wind and impact", "Playing better"),
    12: ("ai-score-plan", "The AI's score plan", "Playing better"),
    7: ("developer-menu", "Reset buttons and developer menu", "Hidden in the game"),
    8: ("betting-modes", "Unused betting modes", "Hidden in the game"),
    16: ("pal-timing", "European timing (PAL)", "Other versions"),
    17: ("japanese-national-tournament", "Japan's National Tournament mode", "Other versions"),
}
PLAY, CODE, LIKELY = "Tested in play", "Read from the code", "Likely"
# Section, question, answer, how sure, phrase that must be in that section
ANSWERS = [
    (1, "How do I unlock everything?", "Enter <strong>AFGSHA</strong> as your player name. Use a spare memory card, because there may be no way to undo it.", PLAY, "enter AFGSHA as your player name"),
    (3, "How do I get Mochi?", "Chip in for birdie or better twice in one round.", PLAY, "2 chip-ins for birdie or better in one round"),
    (3, "How do I get the capsules?", "Beat a set score on certain courses, such as 7 under on Blue Lagoon.", PLAY, "Capsule 01   Blue Lagoon, 7 under or better"),
    (3, "How do I get Kawana?", "Play 10 rounds on any course. Training and multiplayer don't count.", PLAY, "10 rounds that count, on any course"),
    (3, "How do I get Mini Golf 2?", "Score 120 or more in one minigolf round.", PLAY, "score 120 or more in one mini-golf round"),
    (4, "How do I get the other courses?", "Pass Stage Trials. The first eight each give you a course.", PLAY, "The first eight trials each give you a course"),
    (4, "How do I get mirrored courses and back tees?", "Get 10 holes under par for the mirrored course, then 15 for the back tees. Samurai needs 5 and 9.", PLAY, "front tees, 15 holes (9), after the mirrored course"),
    (2, "What does winning a Tournament give me?", "A draw for one of 38 prizes, from your rank or below. You only get things you don't own.", PLAY, "finishing 1st in a Tournament gives you a prize draw"),
    (6, "Are there more hidden passwords?", "None were found besides the 102 known ones.", CODE, "no more passwords were found"),
    (14, "How many points is a chip-in worth?", "Up to 300, from 260 yards or more. It has to be for birdie or better.", CODE, "up to 300 from 260 yards or more"),
    (14, "What are water bounces worth?", "20, 40, 60, 80 and 80 points for up to five bounces.", CODE, "20    40    60    80    80"),
    (15, "How do I hit a rising ball?", "Hit the pole with super or ultra topspin and an exact impact.", CODE, "Only super topspin can rise"),
    (15, "How do I hit a homing ball?", "Hit the pole with backspin of +7 or more. It can still miss.", CODE, "a homing ball needs backspin of +7 or more"),
    (15, "Which way does the flag point?", "The way the wind is blowing.", CODE, "the flag points the way the wind is blowing"),
    (10, "Which voice line means it's in, or very close?", "Each golfer has one, listed on that page. The ball will stop within 1.64 feet of the middle of the hole.", PLAY, "within 0.5 m (1.64 feet)"),
    (13, "Can the camera give the result away?", "Yes, after you skip a shot. Some camera angles are only used for a miss.", CODE, "The useful tells come after you skip a shot"),
    (11, "Do caddies or costumes help?", "No effect was found. Only golfer loyalty helps: full loyalty gives better control and 4 more power shots.", PLAY, "Full gives -0.10 and +4"),
    (9, "How far apart are the aiming grid's lines?", "The first line is half a step from the ball-to-pin line, and the next is one and a half.", CODE, "half a step, then one and a half steps"),
    (9, "How do CPU players hole so many shots?", "They try the shot in secret several times, then play one that went in if they find it.", CODE, "then plays a shot that went in if it finds"),
    (12, "What score do CPU players aim for?", "It depends on the golfer. Hard Z has the lowest plan, at 19 under.", CODE, "Hard Z's base plan is the lowest, at 19 under par"),
    (7, "Is there a reset button combination?", "L1 + L2 + R1 + R2 + Select + Start. Save first.", PLAY, "RESET: L1 + L2 + R1 + R2 + Select + Start"),
    (7, "Is there a developer menu?", "Yes. A cheat code opens it, with sound, character and shot tests.", PLAY, "developer menu that a cheat code can open"),
    (8, "What are the unused betting modes?", "Five bets still have scoring code, but nothing was found that lets you turn them on.", CODE, "five of the game's six bets still have scoring code"),
    (16, "Is the European version easier?", "Yes, a little. The impact zones last 20% longer, though the swing meter takes about the same time to fill.", CODE, "THE SWING METER IS 20% SLOWER IN REAL TIME"),
    (17, "What is the empty menu slot in Japan's version?", "A National Tournament mode opened with passwords. It works offline, and we can make new passwords.", PLAY, "The mode works offline"),
]
# Shouted headings that sentence case would spoil.
NAMES = ["AI", "AI's", "O.B.", "PAL", "SpinType", "TRAJECTORY", "Hz", "Stage Trials"]
MARKS = (("CONFIRMED", "sure"), ("TESTED", "sure"), ("LIKELY", "maybe"), ("UNTESTED", "maybe"), ("OPEN", "open"))


def sentence_case(text):
    """THE AIMING GRID -> The aiming grid. Code addresses and names keep their capitals."""
    words = [w if "0x" in w or re.search(r"[a-z]", re.sub(r"&\w+;", "", w)) else w.lower() for w in text.split(" ")]
    text = " ".join(words)
    text = text[0].upper() + text[1:]
    for name in NAMES:
        text = re.sub(rf"\b{re.escape(name)}(?!\w)", name, text, flags=re.I)
    return re.sub(r"([:.] )([a-z])", lambda m: m[1] + m[2].upper(), text) if re.match(r"\d", text) else text


def dress(body, number):
    """Headings one level up for the page menu, a box around the summary, and colours on how sure each point is."""
    def heading(match):
        name, code = re.fullmatch(r"(.*?)(?: \(([^()]*0x[^()]*)\))?", match[1]).groups()
        return f"## {sentence_case(name)}" + (f'\n\n<p class="art">In the code: {code}</p>' if code else "")

    body = re.sub(r"^### (.+)$", heading, body, flags=re.M)
    # Notes set far to the right in the text file go back to the left edge.
    body = re.sub(r' style="margin-left:(?:[6-9]|\d\d)[\d.]*em"', "", body)
    body = re.sub(r'<p(?: class="line")?>In short: (\w)', lambda m: f'<p class="in-short"><strong>In short:</strong> {m[1].upper()}', body, count=1)
    # Longest words first, so UNTESTED isn't read as TESTED.
    body = re.sub(r"\b(CONFIRMED|UNTESTED|TESTED|LIKELY|OPEN)( IN CODE AND IN PLAY| IN CODE| IN PLAY)?\b(?![^<]*>)", lambda m: f'<b class="mark {dict(MARKS)[m[1]]}">{m[0].capitalize()}</b>', body)
    return re.sub(r"\b([Ss]ections? )((?:\d+(?:-\d+)?(?:, | and )?)+)", lambda m: m[1] + re.sub(r"\d+", lambda n: link(n[0], number), m[2]), body)


def link(text, here=0):
    number = int(text)
    if number not in TOPICS or number == here:
        return text
    return f'<a href="ROOT_{HOME}/{TOPICS[number][0]}/">{text}</a>'


def pages(source, page):
    """Page path -> Markdown, made from the text file and its converted page."""
    page = page.replace('href="../../', 'href="../../../')  # these pages are one folder deeper
    parts = re.split(r"^## (?=\d+\. |LEADS$)", page, flags=re.M)
    intro, topics, leads = parts[0], parts[1:-1], parts[-1]
    text = {int(m[1]): m[2] for m in re.finditer(r"^(\d+)\. [^\n]+\n-{4,}\n(.*?)(?=^\d+\. [^\n]+\n-{4,}\n|^LEADS\n)", source, re.M | re.S)}
    numbers = [int(t.split(".", 1)[0]) for t in topics]
    if sorted(numbers) != sorted(text) or not leads.startswith("LEADS"):
        raise SystemExit("discoveries.txt: sections not found")
    out = {}
    for number, topic in zip(numbers, topics):
        heading, body = topic.split("\n", 1)
        if number not in TOPICS:  # a new section still gets its page
            name = sentence_case(html.unescape(heading.split(". ", 1)[1]))
            TOPICS[number] = (re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")[:50], name, "New")
    for number, topic in zip(numbers, topics):
        name, title, _ = TOPICS[number]
        out[f"{HOME}/{name}.md"] = f"# {title}\n\n{dress(topic.split(chr(10), 1)[1], number)}".replace("ROOT_", "../../../").strip() + "\n"

    for number, question, _, _, phrase in ANSWERS:
        if " ".join(phrase.split()) not in " ".join(text[number].split()):
            raise SystemExit(f"discoveries.txt section {number} no longer says {phrase!r}: check the answer to {question!r}")
    groups = list(dict.fromkeys(g for *_, g in TOPICS.values()))
    home = ["---\nhide: [toc]\n---\n\n# Discoveries\n\nSecrets and hidden rules found by reading the North American game's program files. "
            "Find your question, then open its page for the details.\n"]
    for group in groups:
        home.append(f"## {group}\n")
        rows = [(n, q, a, s) for n, q, a, s, _ in ANSWERS if TOPICS[n][2] == group]
        if rows:
            home.append("<table class=\"answers\"><tr><th>Question</th><th>Answer</th><th>How sure</th></tr>" + "".join(
                f'<tr><td><a href="{TOPICS[n][0]}/">{html.escape(q, quote=False)}</a></td><td>{a}</td>'
                f'<td><b class="mark {"sure" if s == PLAY else "code"}">{s}</b></td></tr>' for n, q, a, s in rows) + "</table>\n")
        home.append("**Pages:** " + " · ".join(f"[{title_case(t)}]({n}.md)" for n, t, g in TOPICS.values() if g == group) + "\n")
    home.append("## Still unknown\n\nThe [open questions](open-questions.md) page lists what's done and what nobody has worked out yet.\n")
    out[f"{HOME}/index.md"] = "\n".join(home)

    # The old list of sections is replaced by the page above. The rest of the introduction moves here.
    keep = intro[intro.index("Each finding is marked"):]
    keep = "<p>" + keep
    for name in re.findall(r"^\d+\. (\S.*?)  +\S", source.split("\nLEADS\n", 1)[1], re.M):
        leads = re.sub(rf"(<li[^>]*>){re.escape(html.escape(name, quote=False))} ", lambda m: f"{m[1]}<strong>{name}:</strong> ", leads, count=1)
    out[f"{HOME}/open-questions.md"] = ("# Open questions\n\n" + dress(leads.split("\n", 1)[1], 0) + "\n\n## How sure each finding is\n\n"
                                        + dress(keep, 0)).replace("ROOT_", "../../../").strip() + "\n"
    return out


def fix_links(text):
    """Point "section 4 of discoveries.txt" in the other guides at that section's page."""
    return re.sub(rf'([Ss]ection )(\d+)( of <a href="((?:\.\./)*){HOME}/)(">)',
                  lambda m: f'{m[1]}{m[2]}{m[3]}{TOPICS[int(m[2])][0]}/{m[5]}' if int(m[2]) in TOPICS else m[0], text)
