"""An mkdocs hook that shows the game's own button pictures wherever a page mentions a PS2 button.

It works on the finished pages, so the text stays in the Markdown files and in the search. The pictures in docs/assets/img/buttons/ are from the game's info sheet (IMG/INPANE/INFO).
Words like Circle and Start mean other things on most pages, so only the pages in WORDS have them replaced. The game has no picture for L3 or R3.
"""
import re

from mkdocs.utils import get_relative_url

WORDS = ("guides/getting-started", "guides/beta-differences", "guides/version-differences", "guides/shot-system", "guides/passwords", "guides/discoveries/", "codes", "game/items", "game/wallpapers")
SYMBOLS = {"□": "square", "✕": "cross", "△": "triangle", "○": "circle", "←": "left", "→": "right", "↑": "up", "↓": "down"}
NAMES = {"dpad": "D-pad"}
SHAPE = r"\b(Circle|Square|Triangle|Cross)\b(?: [Bb]utton\b)?(?! Lead)"
MENU = (r"\b(Start|Select)\b(?= button| \+| or (?:Start|Select)\b| to increase| works without|</td>|: Back)"
        r"|(?<=\+ )(Start|Select)\b|(?<=[Pp]ress )(Start|Select)\b|(?<=Select and )(Start)\b|(?<=Select or )(Start)\b|(?<=acts as )(Start)\b|(?<=press of )(Select)\b")


def picture(name, base):
    label = NAMES.get(name, name.upper() if name[1:].isdigit() else name.capitalize())
    return f'<img class="button" src="{base}{name}.png" alt="{label}" title="{label}">'


def replace(text, base, arrows):
    icon = lambda m: picture(next(g for g in m.groups() if g).lower(), base)
    text = re.sub(r"(?<![\w-])([LR][12])(?: buttons?\b)?(?![\w-])", icon, text)
    text = re.sub(MENU, icon, text)
    text = re.sub(SHAPE, icon, text)
    text = re.sub(r"\b[Dd]-[Pp]ad\b", lambda m: picture("dpad", base), text)
    if arrows:
        text = re.sub("[" + "".join(SYMBOLS) + "]", lambda m: picture(SYMBOLS[m[0]], base), text)
    return text


def on_post_page(output, page, config):
    if not page.url.startswith(WORDS):
        return output
    base = get_relative_url("assets/img/buttons/", page.url).rstrip("/") + "/"
    start, end = output.index("<article"), output.index("</article>")
    parts, skip = re.split(r"(<[^>]+>)", output[start:end]), []
    for i, part in enumerate(parts):
        tag = re.match(r"<(/?)(pre|code|h[1-6]|script|style)\b", part) if i % 2 else None
        if tag:
            skip.pop() if tag[1] and skip else skip.append(tag[2])
        elif i % 2 == 0 and part.strip() and not skip:
            following = parts[i + 1] if i + 1 < len(parts) and parts[i + 1] == "</td>" else ""
            done = replace(part + following, base, "getting-started" in page.url or "wallpapers" in page.url)
            parts[i] = done[:len(done) - len(following)]
    return output[:start] + "".join(parts) + output[end:]
