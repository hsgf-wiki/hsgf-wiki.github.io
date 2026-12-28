"""Build the signpost typeface: letters redrawn from the lettering on the game's menu signs and banners.
Every letter is a set of pen strokes of one width with flat ends, then the whole font leans a little.

Usage (needs fonttools, brotli and shapely): make_font.py docs/assets/fonts/signpost   (writes .ttf and .woff2)"""
import math, sys
from shapely.geometry import LineString, Point, box
from shapely.ops import unary_union
from shapely.affinity import scale, skew
from shapely.geometry.polygon import orient
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString

W, CAP, X, DESC, LEAN = 142, 700, 530, -105, 3.5
H = W / 2
T, M = CAP - H, X - H          # pen height for tops of capitals and small letters

def pen(pts, w=W, lo=None, hi=None):
    s = LineString(pts).buffer(w / 2, cap_style="flat", join_style="mitre", mitre_limit=6)
    return s if lo is None else s.intersection(box(-500, lo, 2000, hi))
def L(*p, w=W): return pen(p, w)
def D(*p, lo=0, hi=CAP, w=W):  # slanted strokes, cut level at the top and bottom
    p = list(p)
    def out(a, b):
        d = math.dist(a, b); return (a[0] + (a[0] - b[0]) * 120 / d, a[1] + (a[1] - b[1]) * 120 / d)
    return pen([out(p[0], p[1])] + p[1:-1] + [out(p[-1], p[-2])], w, lo, hi)
def arc(cx, cy, rx, ry, a, b, n=72):
    return [(cx + rx * math.cos(math.radians(a + (b - a) * i / n)), cy + ry * math.sin(math.radians(a + (b - a) * i / n))) for i in range(n + 1)]
def ring(cx, cy, rx, ry, w=W):
    from shapely.geometry import Polygon
    return Polygon(arc(cx, cy, rx + w / 2, ry + w / 2, 0, 360), [arc(cx, cy, rx - w / 2, ry - w / 2, 0, 360)])
def curve(start, *segs):
    out, p = [start], start
    for s in segs:
        if len(s) == 2 and not isinstance(s[0], tuple): out.append(s); p = s; continue
        a, b, c = s
        for i in range(1, 33):
            t = i / 32; u = 1 - t
            out.append(tuple(u**3 * p[k] + 3 * u * u * t * a[k] + 3 * u * t * t * b[k] + t**3 * c[k] for k in (0, 1)))
        p = c
    return out
def dot(x, y, r=78): return Point(x, y).buffer(r, 24)

def within(s, x0, x1): return s.intersection(box(x0, -500, x1, 1200))
def side(s, a, b, right=True):  # keep the part of a stroke on one side of the line a-b
    from shapely.geometry import Polygon
    k = 3000 / math.dist(a, b); dx, dy = (b[0] - a[0]) * k, (b[1] - a[1]) * k; nx, ny = (dy, -dx) if right else (-dy, dx)
    p, q = (a[0] - dx, a[1] - dy), (b[0] + dx, b[1] + dy)
    return s.intersection(Polygon([p, q, (q[0] + nx, q[1] + ny), (p[0] + nx, p[1] + ny)]))

WIDE = 1.09
G = {}
def g(ch, *parts): G[ch] = unary_union(parts)
def bowl(cx=237): return ring(cx, X / 2, 166, M - X / 2)
def arch(x0, x1, foot=0): 
    c = (x0 + x1) / 2; return pen(arc(c, 300, (x1 - x0) / 2, M - 300, 180, 0) + [(x1, foot)])

# Small letters
g("a", pen(arc(222, 300, 166, M - 300, 158, 0) + [(388, 0)]), ring(218, 165, 147, 97, 134))
g("b", L((H, 0), (H, CAP)), bowl())
g("c", pen(arc(240, X / 2, 169, M - X / 2, 47, 313)))
g("d", L((403, 0), (403, CAP)), bowl())
g("e", pen(arc(240, X / 2, 169, M - X / 2, 0, 318)), L((100, 243), (476, 243), w=98))
g("f", pen(curve((335, T), (285, T), ((205, T), (165, 595), (165, 520)), (165, 0))), L((5, M), (320, M), w=128))
g("g", ring(232, 312, 161, X - 58 - 312, 126), pen(curve((400, X), (400, 95), ((400, 0), (335, -40), (235, -40)), ((180, -40), (140, -35), (95, -18))), 128))
g("h", L((H, 0), (H, CAP)), arch(H, 390))
g("i", L((H + 5, 0), (H + 5, X)), dot(H + 5, 660))
g("j", pen(curve((165, X), (165, 60), ((165, -10), (125, -38), (60, -38)), (10, -36)), 134), dot(165, 660))
g("k", L((H, 0), (H, CAP)), within(D((385, X), (120, 215), hi=X), H, 900), side(D((215, 330), (400, 0), hi=X), (120, 215), (385, X)))
g("l", L((H, 0), (H, CAP)))
g("m", L((H, 0), (H, X)), arch(H, 314), arch(314, 557))
g("n", L((H, 0), (H, X)), arch(H, 390))
g("o", ring(247, X / 2, 176, M - X / 2))
g("p", L((H, DESC), (H, X)), bowl())
g("q", L((403, DESC), (403, X)), bowl())
g("r", L((H, 0), (H, X)), pen(arc(262, 280, 191, M - 280, 180, 66)))
g("s", pen(curve((385, 372), ((350, 435), (290, M), (225, M)), ((130, M), (76, 430), (76, 377)), ((76, 315), (140, 297), (225, 275)), ((315, 252), (376, 228), (376, 158)), ((376, 96), (310, H), (222, H)), ((145, H), (85, 98), (45, 160))), 134))
g("t", pen(curve((165, CAP), (165, 165), ((165, 95), (195, H - 6), (255, H - 6)), (322, H - 6)), 138), L((5, M), (325, M), w=128))
g("u", L((390, 0), (390, X)), pen([(H, X)] + arc(230, 230, 159, 230 - H, 180, 360)))
g("v", D((75, X), (243, 52), (411, X), hi=X))
g("w", D((72, X), (205, 62), (352, 440), (499, 62), (632, X), hi=X, w=130))
g("x", D((82, X), (398, 0), hi=X), D((398, X), (82, 0), hi=X))
g("y", D((412, X), (190, DESC), lo=DESC, hi=X), side(D((75, X), (262, 95), hi=X), (190, DESC), (412, X), False))
g("z", L((30, M), (410, M), w=130), L((30, H - 6), (425, H - 6), w=130), within(D((335, M), (120, H), hi=X), 30, 418))
# Capitals
g("A", D((68, 0), (312, 655), (556, 0)), L((160, 205), (464, 205), w=122))
g("B", L((H, 0), (H, CAP)), pen(curve((H, T), (270, T), ((390, T), (425, 570), (425, 505)), ((425, 440), (390, 375), (270, 375)), (H, 375)), 136), pen(curve((H, 375), (290, 375), ((420, 375), (463, 300), (463, 222)), ((463, 145), (420, H), (290, H)), (H, H)), 136))
g("C", pen(arc(327, CAP / 2, 256, T - CAP / 2, 47, 313)))
g("D", L((H, 0), (H, CAP)), pen(curve((H, T), (215, T), ((400, T), (492, 515), (492, 350)), ((492, 185), (400, H), (215, H)), (H, H))))
g("E", L((H, 0), (H, CAP)), L((H, T), (480, T)), L((H, 358), (450, 358), w=130), L((H, H), (490, H)))
g("F", L((H, 0), (H, CAP)), L((H, T), (480, T)), L((H, 335), (440, 335), w=134))
g("G", pen(arc(327, CAP / 2, 256, T - CAP / 2, 47, 345)), L((335, 318), (650, 318), w=128))
g("H", L((H, 0), (H, CAP)), L((495, 0), (495, CAP)), L((H, 360), (495, 360), w=134))
g("I", L((H, 0), (H, CAP)))
g("J", pen(curve((365, CAP), (365, 235), ((365, 120), (305, H), (212, H)), ((125, H), (70, 120), (62, 225)))))
g("K", L((H, 0), (H, CAP)), within(D((480, CAP), (130, 265)), H, 900), side(D((245, 420), (505, 0)), (130, 265), (480, CAP)))
g("L", L((H, 0), (H, CAP)), L((H, H), (470, H)))
g("M", L((H, 0), (H, CAP)), L((605, 0), (605, CAP)), D((H + 12, CAP), (338, 225), (593, CAP)))
g("N", L((H, 0), (H, CAP)), L((513, 0), (513, CAP)), D((H + 14, CAP), (499, 0)))
g("O", ring(338, CAP / 2, 267, T - CAP / 2))
g("P", L((H, 0), (H, CAP)), pen(curve((H, T), (270, T), ((400, T), (447, 545), (447, 465)), ((447, 385), (400, 300), (270, 300)), (H, 300))))
g("Q", ring(338, CAP / 2, 267, T - CAP / 2), D((375, 230), (590, 0), lo=-30))
g("R", L((H, 0), (H, CAP)), pen(curve((H, T), (275, T), ((400, T), (445, 555), (445, 480)), ((445, 405), (400, 330), (275, 330)), (H, 330))), D((270, 340), (475, 0), hi=350))
g("S", pen(curve((497, 500), ((455, 590), (385, T), (290, T)), ((165, T), (88, 585), (88, 505)), ((88, 415), (175, 393), (290, 362)), ((410, 330), (492, 298), (492, 207)), ((492, 118), (405, H), (287, H)), ((185, H), (100, 112), (50, 210)))))
g("T", L((5, T), (535, T)), L((270, 0), (270, CAP)))
g("U", pen([(H, CAP)] + arc(283, 283, 212, 283 - H, 180, 360) + [(495, CAP)]))
g("V", D((78, CAP), (305, 52), (532, CAP)))
g("W", D((75, CAP), (245, 72), (420, 575), (595, 72), (765, CAP), w=136))
g("X", D((88, CAP), (497, 0)), D((497, CAP), (88, 0)))
g("Y", D((80, CAP), (297, 330), (514, CAP)), L((297, 0), (297, 360)))
g("Z", L((40, T), (525, T)), L((25, H), (535, H)), within(D((440, T), (120, H)), 25, 530))
# Digits
g("0", ring(253, 350, 180, T - 350, 138))
g("1", L((205, 0), (205, CAP)), within(D((205, 640), (20, 505), lo=430, w=125), 0, 276))
g("2", pen(curve((68, 490), ((85, 580), (150, T), (240, T)), ((345, T), (410, 575), (410, 495)), ((410, 400), (330, 330), (110, 90))), 138), L((25, H), (490, H)))
g("3", pen(curve((62, 535), ((95, 600), (155, T), (235, T)), ((340, T), (400, 580), (400, 510)), ((400, 430), (340, 375), (190, 375))), 134), pen(curve((190, 375), ((350, 375), (425, 310), (425, 225)), ((425, 130), (345, H), (235, H)), ((140, H), (75, 115), (45, 195))), 134))
g("4", within(D((330, CAP), (75, 215), w=128, lo=135), 15, 436), L((15, 200), (510, 200), w=130), L((365, 0), (365, CAP)))
g("5", L((95, T), (450, T), w=134), D((130, CAP), (110, 350), lo=310, w=130), pen(curve((150, 395), ((180, 420), (195, 430), (240, 430)), ((360, 430), (425, 350), (425, 250)), ((425, 140), (350, H), (235, H)), ((145, H), (80, 110), (45, 180))), 134))
g("6", ring(253, 232, 180, 162, 136), pen(curve((420, 575), ((385, 615), (340, T + 2), (285, T + 2)), ((140, T + 2), (73, 480), (73, 260))), 136))
g("7", L((25, T), (480, T)), within(D((405, T), (190, 0)), 0, 480))
g("8", ring(253, 505, 158, 126, 132), ring(253, 212, 182, 144, 136))
g("9", ring(253, CAP - 232, 180, 162, 136), pen(curve((86, 125), ((121, 85), (166, H - 2), (221, H - 2)), ((366, H - 2), (433, 220), (433, 440))), 136))
# Tidier joins: no nicks where round strokes meet stems, and slants that meet the corners of their bars
from shapely.geometry import Polygon
from shapely.affinity import rotate
def add(ch, *parts): G[ch] = unary_union([G[ch], *parts])
add("a", box(218, 1, 330, 130)); add("b", box(H, 0, 237, W)); add("d", box(237, 0, 403, W)); add("p", box(H, X - W, 237, X)); add("q", box(237, X - W, 403, X)); add("g", box(232, X - 126, 464, X))
add("h", box(H, X - W, 230, X)); add("n", box(H, X - W, 230, X)); add("m", box(H, X - W, 192, X)); add("r", box(H, X - W, 262, X)); add("u", box(230, 0, 390, W))
def notch(sx, px, y, dip):  # the gap between a stem and the curve that leaves it
    px = max(sx - 115, min(sx + 115, px)); q = sx - px
    return Polygon(curve((px, y), ((px + q * .5, y), (sx - q * .22, y + dip * .4), (sx, y + dip))) + [(sx, y - dip), (px, y - dip)])
for c, sx, px in (("a", 317, 218), ("b", W, 237), ("d", 332, 237), ("u", 319, 230)): G[c] = G[c].difference(notch(sx, px, 0, 55))
for c, sx, px in (("h", W, 230), ("n", W, 230), ("m", W, 192), ("r", W, 262), ("p", W, 237), ("q", 332, 237), ("g", 336, 232)): G[c] = G[c].difference(notch(sx, px, X, -55))
def oval(cx, cy, rx, ry): return Polygon(arc(cx, cy, rx, ry, 0, 360))
g("e", pen(arc(240, X / 2, 169, M - X / 2, 0, 318)), box(100, 194, 480, 292).intersection(oval(240, X / 2, 240, X / 2)))
g("G", pen(arc(327, CAP / 2, 256, T - CAP / 2, 47, 356)), box(335, 254, 660, 382).intersection(oval(327, CAP / 2, 327, CAP / 2)))
g("z", box(30, 400, 410, X), box(30, 0, 425, 130), Polygon([(410, 401), (221, 401), (30, 129), (219, 129)]))
g("Z", box(40, 558, 525, CAP), box(25, 0, 535, W), Polygon([(525, 559), (338, 559), (25, 141), (212, 141)]))
g("1", box(134, 0, 276, 560), Polygon([(276, 500), (276, CAP), (184, CAP), (0, 585), (0, 465), (134, 520)]))
g("5", box(65, CAP - 134, 450, CAP), Polygon([(65, CAP), (195, CAP), (173, 310), (43, 310)]), pen(curve((90, 372), ((150, 410), (195, 430), (240, 430)), ((360, 430), (425, 350), (425, 250)), ((425, 140), (350, H), (235, H)), ((145, H), (80, 110), (45, 180))), 134).difference(box(-99, 255, 120, 999)))
g("9", rotate(G["6"], 180, origin=(253, 350)))
# Marks
d = 80
tail = Polygon([(160, 80), (157, 44), (84, -110), (20, -110), (64, 48)])
g("*", *[rotate(box(157, 520, 243, 700), a, origin=(200, 520)) for a in (0, 72, 144, 216, 288)])
g(".", dot(d, d)); g(",", dot(d, d), tail); g(":", dot(d, d), dot(d, 410)); g(";", dot(d, 410), dot(d, d), tail)
g("!", dot(d, d), D((d, CAP), (d, 215), lo=215)); g("-", L((20, 262), (290, 262), w=128)); g("–", L((20, 262), (420, 262), w=128)); g("—", L((20, 262), (640, 262), w=128))
g("?", dot(238, d), pen(curve((62, 500), ((80, 585), (145, T), (232, T)), ((340, T), (400, 575), (400, 500)), ((400, 395), (238, 395), (238, 215))), 136))
g("'", L((60, 440), (60, CAP), w=110)); g("’", G["'"]); g("‘", G["'"]); g('"', L((60, 440), (60, CAP), w=110), L((230, 440), (230, CAP), w=110)); g("“", G['"']); g("”", G['"'])
g("(", pen(curve((230, 770), ((40, 560), (40, 140), (230, -70))), 122)); g(")", pen(curve((60, 770), ((250, 560), (250, 140), (60, -70))), 122))
g("+", L((20, 300), (440, 300), w=128), L((230, 90), (230, 510), w=128)); g("=", L((20, 390), (440, 390), w=118), L((20, 190), (440, 190), w=118)); g("/", D((350, CAP), (70, 0), w=120))
g(">", L((60, 520), (400, 300), (60, 80), w=125)); g("<", L((400, 520), (60, 300), (400, 80), w=125))
g("%", ring(160, 530, 105, 115, 100), ring(560, 170, 105, 115, 100), D((560, CAP), (160, 0), w=105))
g("&", pen(curve((560, 20), (190, 430), ((110, 520), (150, 640), (265, 640)), ((375, 640), (410, 530), (320, 460)), (200, 385), ((60, 300), (40, 65), (235, 65)), ((390, 65), (480, 180), (505, 330))), 122))
g("#", D((230, CAP), (150, 0), w=100), D((440, CAP), (360, 0), w=100), L((30, 475), (570, 475), w=100), L((10, 220), (550, 220), w=100))

SPACE, SIDE = 235, 38
TIGHT = {c: 18 for c in "AVWTvwyTYXkxz"} | {c: 26 for c in "OCGQocedqgS0369"}

def build(path):
    names, cmap, glyphs, metrics = [".notdef", "space"], {32: "space", 0xA0: "space"}, {}, {}
    def draw(shape):
        p = TTGlyphPen(None)
        for poly in getattr(shape, "geoms", [shape]):
            if poly.area < 60: continue
            poly = orient(poly.simplify(0.7), -1)
            for r in [poly.exterior, *poly.interiors]:
                pts = [(round(x * 2), round(y * 2)) for x, y in r.coords[:-1]]
                p.moveTo(pts[0]); [p.lineTo(q) for q in pts[1:]]; p.closePath()
        return p.glyph()
    glyphs[".notdef"], metrics[".notdef"] = draw(box(40, 0, 440, 700).difference(box(100, 60, 380, 640))), (960, 80)
    glyphs["space"], metrics["space"] = TTGlyphPen(None).glyph(), (SPACE * 2, 0)
    for ch, shape in G.items():
        n = f"uni{ord(ch):04X}"; names.append(n); cmap[ord(ch)] = n
        shape = scale(shape, WIDE, 1, origin=(0, 0)); x0, _, x1, _ = shape.bounds; s = TIGHT.get(ch, SIDE)
        from shapely.affinity import translate
        shape = skew(translate(shape, s - x0), LEAN, origin=(0, 265))
        glyphs[n] = draw(shape); metrics[n] = (round((x1 - x0 + 2 * s) * 2), 0)
    fb = FontBuilder(2000, isTTF=True); fb.setupGlyphOrder(names); fb.setupCharacterMap(cmap); fb.setupGlyf(glyphs)
    glyf = fb.font["glyf"]; metrics = {n: (a, getattr(glyf[n], "xMin", 0) or 0) for n, (a, _) in metrics.items()}
    fb.setupHorizontalMetrics(metrics); fb.setupHorizontalHeader(ascent=1800, descent=-500)
    fb.setupNameTable({"familyName": "HSG Signpost", "styleName": "Bold", "uniqueFontIdentifier": "HSGSignpost-1", "fullName": "HSG Signpost Bold", "psName": "HSGSignpost-Bold", "version": "Version 1.0"})
    fb.setupOS2(sTypoAscender=1800, sTypoDescender=-500, usWinAscent=1800, usWinDescent=500, usWeightClass=700, sxHeight=1060, sCapHeight=1400, fsSelection=0x20); fb.setupPost(); fb.font["head"].macStyle = 1
    u = lambda s: "[" + " ".join(f"uni{ord(c):04X}" for c in s) + "]"
    k = [("T", "aceosdgqrunmpvwyz.,-", -110), ("VWY", "aceosdgq.,-", -70), ("P", "a.,", -60), ("A", "TVWYvwy", -70), ("L", "TVWYvy'\"", -90), ("TVWY", "A", -80), ("r", "a.,", -30), ("vwy", ".,", -70), ("F", "a.,", -60), ("R", "TVWY", -25), ("k", "eocda", -25)]
    addOpenTypeFeaturesFromString(fb.font, "feature kern {\n" + "\n".join(f"pos {u(a)} {u(b)} {v};" for a, b, v in k) + "\n} kern;")
    fb.save(path + ".ttf"); fb.font.flavor = "woff2"; fb.font.save(path + ".woff2")

if __name__ == "__main__": build(sys.argv[1])
