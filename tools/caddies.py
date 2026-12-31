"""Make a page for each North American caddie (docs/game/caddies/) and link the cards on docs/game/caddies.md to them.

tools/golfers.py runs this at the end. The bios are the game's own, from the Items menu (MENU.BIN 0x1B122-0x1B51A).

Usage: python tools/caddies.py
"""
import re
from pathlib import Path

import dialogue
import returning

DOCS = Path(__file__).parents[1] / "docs"
OUT = DOCS / "game/caddies"
# In the order of the game's caddie list.
BIOS = {
    "Amy": "28-year old female nurse. Her sexy voice and gentle manners attract many a fan.",
    "Bertha": "You can count on this big momma for great advice. Returning favorite from Hot Shots 3.",
    "Kayla": "7-year old who loves to help out as a caddie. She will give you sweet and honest advice.",
    "Greg": "50-year old pro with a trademark mustache. The man golfers can count on.",
    "Simon": "68-year old butler with a handlebar mustache. Gentleman manners bring maturity.",
    "Sophie": "27-year old returning caddie from Hot Shots 3. Don't let her costume distract you!",
    "Kaz": "A 55-year old veteran sushi chef. Might seem like a grouch but loves the game.",
    "Mochi": "A 2-year old Boston Terrier caddie. Wanders the courses looking for a golf-loving master.",
    "Clank": "The perfect robot side-kick for golfers looking to get a technological edge over the competition!",
    "Daxter": "Professional side-kick and fur meister. Loves jokes, animals, and hair conditioner.",
}
# The same character's name in other versions -> the name here
OTHERS = {"Sean": "Greg", "Ozzie": "Simon", "Gantetsu": "Kaz", "Arthur": "Kaz"}
ALSO = {"Greg": "Sean in Japan and Europe", "Simon": "Ozzie in Japan", "Kaz": "Gantetsu in Japan, Arthur in Europe"}


def main():
    from golfers import rows, table
    page = DOCS / "game/caddies.md"
    text = page.read_text(encoding="utf-8")
    prices = {r[2]: r[3] for r in rows("shop-prices")[1:]}
    voices = {r[2]: r[3] for r in rows("voice-cast")[1:] if r[0] == "North America" and r[1].startswith("cadd") and r[3]}
    OUT.mkdir(exist_ok=True)
    for old in OUT.glob("*.md"):
        old.unlink()
    for name, bio in BIOS.items():
        picture, how = re.search(rf'<div class="card person">(<img [^>]*us-{name.lower()}\.webp[^>]*>)<p><strong>.*?</strong></p><p>(.*?)<br>', text).groups()
        picture = picture.replace("../../assets", "../../../assets").replace(' loading="lazy"', "")
        facts = [("How to get", how), ("Price", f"{int(prices[name]):,} points in the shop" if prices[name].isdigit() else ""), ("Other names", ALSO.get(name)), ("Voice", voices.get(name)), returning.row(returning.CADDIES, name, "../../returning/")]
        parts = [f"---\nhide: [toc]\n---\n\n# {name}\n", f'<div class="course-top golfer-top"><div class="card person">{picture}</div><div>\n<blockquote class="bio"><p>{bio}</p><p class="art">— Items menu</p></blockquote>\n{table(facts)}</div></div>\n']
        if name in dialogue.VIDEOS:
            parts.append(f"## Voice Lines\n\n[What {name} says](../../guides/caddie-dialogue-trees.md#{name.lower()}) after a shot can tell you where the ball will stop. Evking22 recorded every line.\n\n"
                         f"<https://www.youtube.com/watch?v={dialogue.VIDEOS[name]}>\n")
        else:
            parts.append(f"{name} only [barks, whines and growls](../../guides/caddie-dialogue-trees.md#{name.lower()}).\n")
        parts.append("[All caddies](../caddies.md).\n")
        (OUT / f"{name.lower()}.md").write_text("\n".join(parts), encoding="utf-8")

    def link(match):
        name = OTHERS.get(match[2], match[2])
        return f'{match[1]}<a href="{name.lower()}/">{match[2]}</a>{match[3]}' if name in BIOS else match[0]
    page.write_text(re.sub(r'(<div class="card person"><img [^>]*><p><strong>)(?:<a [^>]*>)?([^<]+)(?:</a>)?(</strong>)', link, text), encoding="utf-8")
    print(len(BIOS), "caddies")


if __name__ == "__main__":
    main()
