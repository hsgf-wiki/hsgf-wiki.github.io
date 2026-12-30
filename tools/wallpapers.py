"""Build docs/game/wallpapers.md: the menu wallpapers, and the loading messages from data/loading-messages.txt.

The pictures are made by make_pictures.sh.
"""
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PHOTOS = ["Big Ben in London", "A beach under the clouds", "A golf course by the sea", "The moai of Easter Island", "The Arc de Triomphe in Paris", "Red rocks in the desert", "A temple in the fall",
          "A beach volleyball net", "Hay bales", "The Great Wall of China", "A golf course by Mt. Fuji", "A rocky coast", "An Old West town", "A road through the birches", "Clouds"]
COURSES = ["Mt. Sakura", "Aloha Beach Resort", "Western Valley", "Bagpipe Classic", "United Forest", "Northern Fox", "Wild Green", "Day Dream", "Silk Road Classic", "Blue Lagoon", "Fujizakura",
           "Kawana Hotel", "Samurai Golf Club"]
NUMBER = {"Wild Green": 8, "Day Dream": 7}   # the wallpapers have these two the other way round

# What the game says, with the typo in [ ], what it should say, and a note
TYPOS = [
    ("On the Loading Screens", [
        ("you have to beat [you] opponent", "you have to beat your opponent", ""),
        ("number of points[.T]he longer the distance", "number of points. The longer the distance", "No space"),
        ("Full Power Mode, as[  ]well.", "Full Power Mode, as well.", "Two spaces"),
        ("making[  ]the game much more speedy than before", "making the game much speedier than before", "Two spaces"),
        ("that allows many[   ]players to play rounds", "that allows many players to play rounds", "Three spaces"),
        ("you will[   ]get kicked out of the game", "you will get kicked out of the game", "Three more, in the same message"),
        ("improved tremendously in HOT SHOTS GOLF FORE[ ! .]", "improved tremendously in HOT SHOTS GOLF FORE!", "One mark is plenty"),
        ("The effects of your swings[ , ]your trajectories", "The effects of your swings, your trajectories", "The space goes after the comma"),
        ("various \"HSG Rules\" such as \"Sand Trap +2\" or \"[HSG Rules]\"", "various \"HSG Rules\" such as \"Sand Trap +2\"", "HSG Rules, such as HSG Rules"),
        ("a limit on the number of [use]", "a limit on the number of uses", ""),
        ("your [courses] experience level", "your course's experience level", ""),
        ("all the thrills and [excitements]", "all the thrills and excitement", "")]),
    ("In the Menus", [
        ("A [diginified] golfer famous for his power shots.", "A dignified golfer famous for his power shots.", "So much for that"),
        ("The Tourney Stage was [downed].", "Your Tourney Stage went down.", ""),
        ("The love to (name) [becomes deep].", "Your love for (name) grows deeper.", "You get this from a loyalty password"),
        ("It [became possible to confront] all characters.", "You can now play against all characters.", ""),
        ("Price-reduction sale is [carried out in a store].", "The shop is having a sale.", "Not just any store, a store"),
        ("Play data was [unable to save].", "Play data could not be saved.", "It tried its best"),
        ("[A upload] error has occurred.", "An upload error has occurred.", ""),
        ("Total no. of [hole-in-ones].", "Total no. of holes-in-one.", ""),
        ("Louise loves [to Bingo] in her party outfit.", "Louise loves to play Bingo in her party outfit.", "Not a typo if you believe in yourself")]),
    ("Where Players Can't See", [
        ("[defferent] hole no", "different hole no", ""),
        ("[Inpact]", "Impact", "The most important word in the game"),
        ("[banker] smooth cancel!", "bunker smooth cancel!", "Probably"),
        ("[skiped] macroblock in I [picure] is not allowed", "skipped macroblock in I picture is not allowed", "Two in one line, from the movie player"),
        ("unknown picture [sutructure]", "unknown picture structure", ""),
        ("Invalid [modion] type", "Invalid motion type", "")]),
]


def typos():
    out = []
    for title, lines in TYPOS:
        rows = []
        for text, right, note in lines:
            text = re.sub(r"\[(.*?)\]", lambda m: "<mark>" + (m[1].replace(" ", "&nbsp;") if not m[1].strip(" !.,") else m[1]) + "</mark>", html.escape(text, quote=False))
            rows.append(f"<tr><td>{text}</td><td>{html.escape(right, quote=False)}</td><td>{note}</td></tr>")
        out.append(f'### {title}\n\n<div class="typos"><table><thead><tr><th>In the game</th><th>Should be</th><th>Notes</th></tr></thead><tbody>{"".join(rows)}</tbody></table></div>\n')
    return "\n".join(out)


def figure(folder, number, title, text=""):
    large = f"../../assets/img/{folder}/{number}.webp"
    small = f"../../assets/img/{folder}/small/{number}.webp"
    note = f"<span>{text}</span>" if text else ""
    return (f'<figure style="--ar:1.333"><a class="frame" href="{large}"><img src="{small}" width="320" height="240" alt="{html.escape(title)}" loading="lazy"></a>'
            f"<figcaption><strong>{title}</strong>{note}</figcaption></figure>")


def main():
    photos = [figure("walls", f"{n:02}", title, f"Wallpaper {n}") for n, title in enumerate(PHOTOS, 1)]
    paintings = [figure("courses", f"{NUMBER.get(name, i + 1):02}", name, f"Wallpaper {i + 16}") for i, name in enumerate(COURSES)]
    messages, count = [], 0
    for line in (ROOT / "data/loading-messages.txt").read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            messages.append(f"\n### {line[3:]}\n")
        elif not line.startswith("#"):
            count += 1
            messages.append(f"- {html.escape(line.split(' ', 1)[1], quote=False)}")
    gallery = lambda figures: f'<div class="gallery disc walls">{"".join(figures)}</div>\n'
    screens = [figure("loading", "tip", "Most messages"), figure("loading", "tournament", "The three tournament ranks"), figure("loading", "course", "VTR replays", "The course's painting with its name")]
    (ROOT / "docs/game/wallpapers.md").write_text(
        "# Wallpapers and Loading Screens\n\nThe 28 wallpapers for the game's menus, every message it shows while it loads, and its [best typos](#typos). Click a picture to see it larger.\n\n"
        "## Photos\n\nYou have wallpapers 1 to 5 from the start. [Wallpaper Set 1](items.md) adds 6 to 15.\n\n" + gallery(photos)
        + "\n## Course Paintings\n\n[Wallpaper Set 2](items.md) adds these. The game also shows them while a VTR replay loads. The names are the courses they show.\n\n" + gallery(paintings)
        + "\n## Loading Screens\n\n" + gallery(screens)
        + f"\n## Loading Messages\n\nAll {count} from the North American version, with the game's own spelling but not its spacing. The order is ours.\n" + "\n".join(messages)
        + "\n\n## Typos\n\nThe best ones we found in the North American version. We don't know if every menu message shows up in play.\n\n" + typos()
        + '\n\n<p class="art">Art from the game, © 2004 Sony Computer Entertainment / Clap Hanz.</p>\n', encoding="utf-8")
    print(count, "messages")


if __name__ == "__main__":
    main()
