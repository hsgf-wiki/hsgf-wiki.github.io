"""The pages behind the signposts: a banner with a golfer on a course, then picture cards for every page in the section.

Usage: python tools/sections.py   (writes the cards into docs; sync_archive.py also uses apply())
"""
import html
import re
from pathlib import Path

from pictures import img

DOCS = Path(__file__).resolve().parent.parent / "docs"

# page -> (course painting, character, banner text, [(group, [(link, title, text, picture)])])
SECTIONS = {
    "game/index.md": ("06", "golfers/us-phoebe", "One game with three names and two casts.", [
        ("Who and Where", [
            ("golfers/", "Golfers", "All 24, with stats, in every version", "golfers/us-mel"),
            ("caddies/", "Caddies", "All 10, and how to get them", "caddies/us-daxter"),
            ("courses/", "Courses", "Every hole of all 15 courses", "courses/02"),
            ("creatures/", "Creatures", "Pandas, UFOs and where to find them", "animals/ba-23"),
            ("spectators/", "Spectators", "All 93 people in the crowd", "shots/gallery")]),
        ("What's in It", [
            ("items/", "Items", "Every club, ball and capsule", "items/club-100t-hammer"),
            ("music/", "Music", "How the songs are made", "items/hsg-cd-music"),
            ("typefaces/", "Typefaces", "Eleven fonts based on the game's lettering", "typefaces/score-calls-game"),
            ("wallpapers/", "Wallpapers", "All 28, plus loading messages and typos", "walls/04"),
            ("online/", "Online Play", "Cups, rooms and heckling", "shots/mngo-lobby"),
            ("cutscenes/", "Cutscenes", "The movies, and how each region's is different", "shots/hole-in-one"),
            ("character-dialogue/", "Character Dialogue", "Everything the golfers say, and when", "golfers/us-regis"),
            ("returning/", "Returning from Hot Shots Golf 3", "Golfers, caddies and courses that came back", "golfers/us-tiffany")])]),
    "guides/index.md": ("07", "caddies/us-greg", "Learn to play, unlock everything, or look inside the game.", [
        ("Playing", [
            ("getting-started/", "Getting Started", "The controls, your first swing and every game mode", "misc/game-screen"),
            ("shot-system/", "Shot System", "The swing meter, impact, spin, ball flight and putting", "shots/swing-note"),
            ("wind-guide/", "Wind Guide", "How windy each course gets, by season", "items/capsule-parasailer"),
            ("caddie-dialogue-trees/", "Caddie Dialogue Trees", "What each caddie says after a shot, and which lines give the result away", "caddies/us-bertha"),
            ("par-4-aces/", "Par 4 Holes-in-One", "The 20 par 4s you can reach in one shot, with videos", "shots/par-4-aces")]),
        ("Unlocking", [
            ("unlock-conditions/", "Unlock Conditions", "How to get every golfer, course, costume and item", "golfers/us-ratchet"),
            ("hsg-rank/", "HSG Rank", "Titles, XP and how to become HSG Man", "golfers/us-zeus"),
            ("passwords/", "Passwords", "All 102 passwords and how they work", "misc/key"),
            ("tournament-prizes/", "Tournament Prizes", "All 38 prizes by rank, and the Stage Trials", "shots/nice-shot")]),
        ("Inside the Game", [
            ("discoveries/", "Discoveries", "Secrets and mechanics found in the game's code", "animals/c-03"),
            ("save-file-format/", "Save File Format", "What's stored in a save, byte by byte", "misc/memory-card"),
            ("unused-content/", "Unused Content", "Objects, models and audio the game never uses", "shots/icon-skull")]),
        ("Versions", [
            ("version-differences/", "Version Differences", "Japan, North America, Europe and Korea compared", "shots/opening-europe"),
            ("beta-differences/", "Beta Differences", "Everything that changed after the public beta", "golfers/us-t-bone"),
            ("early-builds/", "Early Builds", "A May 2004 alpha and two later betas", "misc/wonderland")])]),
    "tables/index.md": ("03", "golfers/us-hubert", "Every number in one place. Click a heading to sort, or type in the box above a table to search it.", [
        ("Golfers and Gear", [
            ("../game/golfers/#exact-numbers", "Golfer Numbers", "The numbers behind the letters", "golfers/us-chaos"),
            ("../game/items/#club-and-ball-numbers", "Club and Ball Numbers", "What each club and ball changes", "items/club-infinity"),
            ("../game/items/#all-shop-prices", "Shop Prices", "What everything costs", "items/pinch-hit-coupon"),
            ("impact-windows/", "Impact Windows", "How many frames you get", "shots/icon-note")]),
        ("Holes and Unlocks", [
            ("hole-info/", "Hole Info", "Par, length, greens and hazards of every hole", "courses/12"),
            ("vs-xp-table/", "VS XP Table", "XP for each VS Mode win", "golfers/us-misaki"),
            ("../guides/passwords/#all-102-passwords", "Passwords", "All 102, with what they give you", "misc/key"),
            ("mng4-national-tournament-passwords/", "Minna no Golf 4 National Tournament Passwords", "Made passwords for the Japanese version", "golfers/jp-aya")]),
        ("Records and People", [
            ("../leaderboards/", "Leaderboards", "The top players on every course", "shots/hole-in-one"),
            ("../history/credits/#voice-cast", "Voice Cast", "Who voices who", "items/hsg-cd-voice"),
            ("../history/credits/#full-staff-list", "Staff", "Everyone who made the game", "shots/credits-sakura"),
            ("../history/box-art/#serials-and-barcodes", "Serials and Barcodes", "Every edition of the game", "misc/cover-usa-greatest-hits")])]),
    "codes.md": ("08", "golfers/us-louise", "Cheat codes and fixes for the PCSX2 emulator.", [
        ("", [
            ("#gallery-freeze-fix", "Gallery Freeze Fix", "Stops rounds freezing on Now Loading", "shots/gallery"),
            ("#hardware-renderer-dark-bar-fix", "Dark Bar Fix", "Fixes the dark shot meter", "shots/meter"),
            ("#wind-up-to-255", "Wind Up to 255", "A 9 can become as much as 255", "shots/wind-64"),
            ("#chip-in-bonus-over-300-points", "Chip-In Bonus", "Goes past 300 points", "shots/opening-europe"),
            ("#minigolf-points-no-50-or-5-limit", "Minigolf Points", "No 50 or -5 limit", "courses/14"),
            ("#copy-victory-poses-in-replays", "Copy Victory Poses", "Japan's replay trick", "items/extra-pose-cam"),
            ("#sam-and-hubert-near-hole-lines", "Sam and Hubert Lines", "Brings back an unused voice line", "golfers/us-sam"),
            ("#give-me-some-sugar-caddies-only", "Give Me Some Sugar", "Every caddie says the same thing", "caddies/us-bertha"),
            ("#perfect-ai-v17", "Perfect AI v17", "The computer tries to hole every shot", "golfers/us-z"),
            ("#unlock-all-menus", "Unlock All Menus", "For the May 2004 alpha", "shots/alpha-main-menu")])]),
    "mods/index.md": ("10", "golfers/us-jak", "Change how the game looks, or play the Japanese version in English.", [
        ("", [
            ("how-to-install-mods/", "How to Install Mods", "Play as Sly Cooper in place of Hubert", "golfers/us-hubert"),
            ("mng4-english-patch/", "Minna no Golf 4 English Patch", "The Japanese version in English", "shots/opening-japan"),
            ("../codes/", "PCSX2 Codes", "Small changes and fixes you can switch on", "items/hot-tip-1")])]),
    "history/index.md": ("09", "golfers/us-zeus", "Where the game came from, and what people have done with it since.", [
        ("", [
            ("timeline/", "Timeline", "Release dates, disc dates and online play", "misc/cover-japan"),
            ("making-of/", "Making Of", "How the voices and the American version were made", "golfers/us-t-bone"),
            ("what-players-said/", "What Players Said", "Forum posts about the beta, online play and Japan's tournaments", "shots/online-meter"),
            ("records/", "Records", "The best scores and rarest shots", "shots/hole-in-one"),
            ("../leaderboards/", "Leaderboards", "The top players on every course", "golfers/us-hubert"),
            ("national-tournaments/", "National Tournaments", "All 135 official and unofficial ones, with their rules", "golfers/jp-aya"),
            ("critic-reviews/", "Critic Reviews", "Scores and summaries of 59 reviews", "golfers/us-emma"),
            ("videos/", "Videos", "Commercials, trailers and promo videos", "items/extra-video"),
            ("legacy/", "Legacy", "Guest characters, real golf links and sales", "caddies/us-clank"),
            ("credits/", "Credits", "Who made the game, and the voice cast", "shots/credits-daydream"),
            ("box-art/", "Box Art", "Covers from every region and the magazine ad", "misc/cover-usa-greatest-hits")])]),
    "archive.md": ("01", "caddies/us-simon", "Music, voices, models, courses and research, all pulled out of the game by fans.", [
        ("", [
            ("../changelog/", "Changelog", "What each version of the archive added", "items/hsg-rules"),
            ("../game/music/", "Music", "What the soundfonts have in them", "items/hsg-cd-music"),
            ("../game/typefaces/", "Typefaces", "See all the fonts", "typefaces/score-calls-game"),
            ("../game/cutscenes/", "Cutscenes", "The movies in folder 07", "shots/clap-hanz")])]),
}
PHOTOS = ("courses/", "walls/", "shots/", "misc/game", "misc/won")   # these fill the card; the rest are cut-outs


def block(page):
    root = "../" * (page.count("/") if page.endswith("index.md") else page.count("/") + 1)
    course, who, text, groups = SECTIONS[page]
    out = [f'<div class="banner" style="--course: url({root}assets/img/courses/{course}.webp)"><p>{html.escape(text)}</p>{img(root, who + ".webp", "")}</div>']
    for group, cards in groups:
        if group:
            out.append(f"## {group}")
        made = []
        for link, title, about, picture in cards:
            kind = "photo" if picture.startswith(PHOTOS) and "icon" not in picture else "sign" if "typefaces" in picture else "cut"
            made.append(f'<a class="card button pick" href="{link}">{img(root, picture + ".webp", "", f""" class="{kind}" """.rstrip())}'
                        f"<strong>{html.escape(title)}</strong><span>{html.escape(about)}</span></a>")
        out.append('<div class="cards picks">\n' + "\n".join(made) + "\n</div>")
    return "<!-- cards -->\n" + "\n\n".join(out) + "\n<!-- /cards -->"


def apply(pages):
    """Put the cards under the title. A plain list of links is replaced; other text stays below."""
    for page in SECTIONS:
        text = re.sub(r"<!-- cards -->.*?<!-- /cards -->\n*", "", pages[page], flags=re.S)
        head, title, rest = re.match(r"(.*?)(^# [^\n]+\n+)(.*)", text, re.S | re.M).groups()
        listed = set(re.findall(r"^- \[[^\]]+\]\(([^)]+)\)", rest, re.M)) if page not in ("codes.md", "archive.md", "game/index.md") else set()
        have = {link.strip("/") for _, cards in SECTIONS[page][3] for link, *_ in cards}
        missing = {x for x in listed if x.removesuffix("/index.md").removesuffix(".md") not in have}
        if missing:
            raise SystemExit(f"{page}: tools/sections.py has no card for {missing}")
        rest = "" if listed or page in ("guides/index.md", "tables/index.md", "mods/index.md", "history/index.md") else rest
        pages[page] = head + title + block(page) + "\n\n" + rest


if __name__ == "__main__":
    pages = {p: (DOCS / p).read_text(encoding="utf-8") for p in SECTIONS}
    apply(pages)
    for p, text in pages.items():
        (DOCS / p).write_text(text, encoding="utf-8")
