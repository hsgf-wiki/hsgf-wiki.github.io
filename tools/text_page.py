"""Turn an archive text file into page content that fits any screen.

Headings become Markdown; paragraphs, lists and tables become simple HTML, so
characters such as * and _ in the text need no escaping. Every word is checked
against the source, and a lost word stops the conversion.
"""
import html
import re
from collections import Counter

RULE = re.compile(r"^(=|-){4,}\s*$")
BULLET = re.compile(r"^( *)(\*|-|\d+\.) +(?=\S)")
GAP = re.compile(r"[^\s.!?] {2,}\S|[.!?] {3,}\S")
WIDE_GAP = re.compile(r"\S {3,}\S")
URL = re.compile(r"https?://(?:[^\s<>\"()]|\([^\s<>\"()]*\))+(?<![.,;:])")
# First cells of rows that are column headings.
HEADERS = set("""Golfer|Golfers|Beta|Clubs|Trial|Club|shot|Pin distance|number|flag|icon|Camera|Save|Course
Finish|Build|Byte|Column 9|At power|Range|Normal range|Total spin|Bounce number|Second shot|Version|Setting
Found a hole-out within|Speed when it first reaches the hole|wind""".replace("\n", "|").split("|"))
# The same, for heading rows whose first cell is empty.
HEADERS_AFTER_BLANK = {"Japan", "recorded", "power", "drift at landing", "Rank points", "Normal"}
# Archive file name -> page path. ROOT is replaced by each page's path to the site root.
LINKS = {}
ROOT = "{ROOT}"


def indent(line):
    return len(line) - len(line.lstrip())


def file_links(text):
    text = html.escape(text, quote=False)
    if not LINKS:
        return text
    names = "|".join(re.escape(n) for n in sorted(LINKS, key=len, reverse=True))
    return re.sub(rf"(?<![\w-])(?:{names})(?!\w)", lambda m: f'<a href="{ROOT}{LINKS[m[0]]}">{m[0]}</a>', text)


def inline(text):
    text = " ".join(text.split())
    out, end = [], 0
    for match in URL.finditer(text):
        url = html.escape(match[0])
        out += [file_links(text[end:match.start()]), f'<a href="{url}">{url}</a>']
        end = match.end()
    return "".join(out) + file_links(text[end:])


def wrapped(previous, line, width):
    """True if line continues previous rather than starting on purpose."""
    if URL.match(line.strip()) or URL.match(previous.strip()):
        return False
    return len(previous.rstrip()) + 1 + len(line.split()[0]) > width - 15


def columns(lines):
    """Start of each column, from gaps two or more wide shared by every line."""
    size = max(map(len, lines))
    blank = [all(i >= len(l) or l[i] == " " for l in lines) for i in range(size)]
    return [i for i in range(size) if not blank[i] and (i == 0 or all(blank[max(0, i - 2):i]))]


def table(lines):
    starts = columns(lines)
    if len(starts) < 2:
        return None
    rows, last = [], ""
    for line in lines:
        cells = [line[a:b].strip() for a, b in zip(starts, starts[1:] + [None])]
        filled = [i for i, c in enumerate(cells) if c]
        if rows and len(filled) == 1 and filled[0] > 0:
            before = rows[-1][filled[0]]
            join = " " if wrapped(last, line, max(map(len, lines)) - 5) else "\n"
            rows[-1][filled[0]] = (before + join + cells[filled[0]]).strip()
        elif rows and rows[-1][0].endswith(" and"):  # a row label that wraps
            rows[-1] = [f"{a} {b}".strip() for a, b in zip(rows[-1], cells)]
        else:
            rows.append(cells)
        last = line
    if any(re.search(r"\S {3,}\S", c) for r in rows for c in r):
        return None
    if len(rows) == 1 and indent(lines[0]) == 0 and rows[0][0].isupper() and len(starts) == 2:
        return f"### {inline(rows[0][0])}\n\n<p>{inline(rows[0][1])}</p>"
    out = ["<table>"]
    for i, row in enumerate(rows):
        head = row[0] in HEADERS or (not row[0] and row[1] in HEADERS_AFTER_BLANK)
        tag = "th" if i == 0 and len(rows) > 1 and head else "td"
        out.append("<tr>" + "".join(f"<{tag}>{"<br>".join(map(inline, c.split(chr(10))))}</{tag}>" for c in row) + "</tr>")
    return "\n".join(out + ["</table>"])


def block_html(block):
    """A table if the columns line up; otherwise split it, or keep it as typed if it is narrow."""
    whole = table(block)
    if whole:
        return whole
    if max(map(len, block)) > 88 and len(block) > 1:
        if indent(block[1]) > indent(block[0]):
            name, _, about = re.sub(r" {2,}", "\0", block[0].strip()).partition("\0")
            first = f"<p><strong>{inline(name)}</strong> {inline(about.replace(chr(0), ' '))}</p>"
            return first + "\n" + block_html(block[1:])
        for size in range(len(block) - 1, 0, -1):
            part = table(block[:size])
            if part:
                return part + "\n" + block_html(block[size:])
    return '<pre class="wrap">' + html.escape("\n".join(block), quote=False) + "</pre>"


def list_html(items):
    out, stack = [], []
    for depth, marker, text in items:
        while stack and stack[-1][0] > depth:
            out.append(f"</li></{stack.pop()[1]}>")
        kind = "ol" if marker[0].isdigit() else "ul"
        if stack and stack[-1][0] == depth and stack[-1][1] != kind:
            out.append(f"</li></{stack.pop()[1]}>")
        if stack and stack[-1][0] == depth:
            out.append("</li>")
        else:
            out.append(f"<{kind}>")
            stack.append((depth, kind))
        value = f' value="{marker[:-1]}"' if kind == "ol" else ""
        out.append(f"<li{value}>{text}")
    while stack:
        out.append(f"</li></{stack.pop()[1]}>")
    return "\n".join(out)


def chunk_html(lines, width, tables):
    """Convert a run of lines that has no blank lines or headings in it."""
    out, i = [], 0

    def gap(n):
        """A two-space gap only counts as a column next to another gapped line."""
        if not (0 <= n < len(lines)) or not GAP.search(lines[n]):
            return False
        near = [lines[k] for k in (n - 1, n + 1) if 0 <= k < len(lines)]
        starts = columns([lines[n]])
        if any(len(starts) == 2 and indent(l) == starts[1] for l in near):  # the second column wraps
            return True
        return bool(WIDE_GAP.search(lines[n]) or any(GAP.search(l) for l in near))

    while i < len(lines):
        line = lines[i]
        if BULLET.match(line):
            items = []
            while i < len(lines) and BULLET.match(lines[i]):
                match = BULLET.match(lines[i])
                depth, body, last = len(match[1]), inline(lines[i][match.end():]), lines[i]
                i += 1
                while (i < len(lines) and indent(lines[i]) > depth and not BULLET.match(lines[i])
                       and not (tables and gap(i))):
                    body += (" " if wrapped(last, lines[i], width) else "<br>\n") + inline(lines[i])
                    last = lines[i]
                    i += 1
                items.append((depth, match[2], body))
            out.append(list_html(items))
            continue
        first = columns([line])
        deep = gap(i + 1) and indent(line) > indent(lines[i + 1]) + 6
        if tables and (gap(i) or deep):
            block = [line]
            i += 1
            while i < len(lines) and not BULLET.match(lines[i]) and (
                    gap(i) or indent(lines[i]) >= (first[1] - 2 if len(first) > 1 else 99)
                    or re.match(r"\S.* and  ", lines[i - 1])):
                block.append(lines[i])
                i += 1
            out.append(block_html(block))
            continue
        level, body, last = indent(line), inline(line), line
        i += 1
        while (i < len(lines) and not BULLET.match(lines[i]) and not (tables and gap(i))
               and wrapped(last, lines[i], width) and (level == 0) == (indent(lines[i]) == 0)):
            body += " " + inline(lines[i])
            last = lines[i]
            i += 1
        more = i < len(lines) and not BULLET.match(lines[i])
        style = f' style="margin-left:{level / 2:g}em"' if level else ""
        kind = ' class="line"' if level or more else ""
        out.append(f"<p{kind}{style}>{body}</p>")
    return "\n".join(out)


def convert(text, tables=True):
    lines = [l.rstrip() for l in text.expandtabs(4).strip("\n").split("\n")]
    lengths = sorted(len(l) for l in lines if len(l) > 60 and not GAP.search(l) and "http" not in l)
    width = lengths[len(lengths) * 9 // 10] if lengths else 100
    out, chunk, i, titled = [], [], 0, False

    def flush():
        if chunk:
            out.append(chunk_html(chunk, width, tables))
            chunk.clear()

    while i < len(lines):
        line = lines[i]
        boxed = RULE.match(line) and i + 2 < len(lines) and RULE.match(lines[i + 2])
        if boxed or (line.strip() and i + 1 < len(lines) and RULE.match(lines[i + 1]) and not RULE.match(line)):
            flush()
            heading = lines[i + 1] if boxed else line
            # The first heading is the file's title; the page already has one.
            out.append(f"## {inline(heading)}" if titled or boxed else f'<p class="source-title">{inline(heading)}</p>')
            titled = True
            i += 3 if boxed else 2
            continue
        if not line.strip():
            flush()
        elif (not chunk and i + 1 < len(lines) and lines[i + 1].strip() and re.match(r"[A-Z0-9]", line)
              and not GAP.search(line) and len(line) < 75 and sum(c.isalpha() for c in line) > 3
              and re.sub(r"\(.*?\)", "", line).upper() == re.sub(r"\(.*?\)", "", line)
              and not line.endswith((".", ",")) and not BULLET.match(line)):
            out.append(f"### {inline(line)}")
        else:
            chunk.append(line)
        i += 1
    flush()
    page = join_tables("\n\n".join(out) + "\n")
    check(lines, page)
    return page


def join_tables(page):
    """Join neighbouring tables that have the same columns and no second heading row."""
    parts = re.split(r"</table>\n<table>\n(?=<tr><td>)", page)
    out = parts[0]
    for part in parts[1:]:
        before = out[out.rindex("<tr>"):].count("</td>")
        same = before == part[:part.index("</tr>")].count("</td>")
        out += ("" if same else "</table>\n<table>\n") + part
    return out


def check(lines, page):
    def words(value):
        return Counter(value.split())
    source = " ".join(
        l if RULE.match(after) else BULLET.sub("", l)
        for l, after in zip(lines, lines[1:] + [""]) if not RULE.match(l))
    result = html.unescape(re.sub(r"</?(?:p|a|strong|ul|ol|li|table|tr|td|th|pre|br)\b[^>]*>",
                                  lambda m: "" if m[0].startswith(("<a", "</a", "<strong", "</strong")) else " ",
                                  re.sub(r"^#+ ", "", page, flags=re.M)))
    a, b = words(source), words(result)
    if a != b:
        raise SystemExit(f"text changed: lost {list((a - b).items())[:8]}, added {list((b - a).items())[:8]}")
