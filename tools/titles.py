"""Title Case for headings and page names."""
import re

SMALL = set("a an the and but or nor for of in on at to by as if".split())
# Words that keep these capitals.
KEEP = {w.lower(): w for w in """HSG VS XP USA AI PAL PCSX2 BIN DM UK ISO SCEA SCES SCPS SCUS SCAJ SCKA AFGSHA CSV PS2 PlayStation Hz mixi""".split()}
KEEP["ai's"] = "AI's"


def word(text, edge):
    """One word, without the punctuation around it."""
    low = text.lower()
    if low in KEEP:
        return KEEP[low]
    if re.match(r"0x|\w+\.(BIN|txt|csv|CD)\b|S[A-Z]{3}-\d|([A-Z]\.)+$", text) or not re.search(r"[A-Za-z]", text):
        return text
    if low in SMALL and not edge:
        return low
    if not text.isupper() and not text.islower() and text[1:] != text[1:].lower():  # McLeod, PlayStation
        return text
    parts = low.split("-")
    return "-".join(p if p in SMALL and 0 < i < len(parts) - 1 else KEEP.get(p, p[:1].upper() + p[1:]) for i, p in enumerate(parts))


def title_case(text):
    words, out = text.split(" "), []
    for i, whole in enumerate(words):
        if whole.startswith("&") and whole.endswith(";"):
            out.append(whole)
            continue
        entities = re.fullmatch(r"([^\w&]*)(.*?)([^\w)]*|[^\w]*)", whole)
        before, core, after = entities.groups()
        if re.fullmatch(r"([A-Z]\.)+", core + after[:1]):  # C.C., O.B.
            out.append(whole)
            continue
        edge = i in (0, len(words) - 1) or before or (i and re.search(r"[:.!?]$|^-$|^&gt;$", words[i - 1]) and words[i - 1].lower() != "mt.")
        out.append(before + word(core, edge) + after)
    return " ".join(out).replace("Minna No Golf", "Minna no Golf").replace("PlayStation 2 the Best", "PlayStation 2 The Best")


def headings(page):
    """Title Case for a page's headings. A technical note in brackets at the end moves to a small line below."""
    out, code = [], False
    for line in page.split("\n"):
        if line.startswith("~~~~"):
            code = not code
        match = None if code else re.match(r"(#{1,4}) (.*?)( \{ [^}]*\})?$", line)
        if not match:
            out.append(line)
            continue
        text, note = match[2], re.fullmatch(r"(.*\S) \(([^()]+)\)", match[2])
        if note and len(match[1]) > 1 and (note[2][0].islower() or re.search(r"0x|\.BIN", note[2])):
            text = note[1]
        else:
            note = None
        out.append(f"{match[1]} {title_case(text)}{match[3] or ''}")
        if note:
            out += ["", f'<p class="art">{note[2][0].upper()}{note[2][1:]}</p>']
    return "\n".join(out)
