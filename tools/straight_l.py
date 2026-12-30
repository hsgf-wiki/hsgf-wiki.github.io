"""Give docs/assets/fonts/label.woff2 a straight l, like the game's ranking screens. The label lettering it comes from has a thinner l with a curled foot.

Usage: python tools/straight_l.py   (needs fontTools; the result is committed)
"""
from pathlib import Path

from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont

FONT = Path(__file__).parents[1] / "docs/assets/fonts/label.woff2"
LEFT, WIDE, LOW, HIGH, ROUND = 72, 165, -1, 696, 26   # a little space on the left, as wide as the uprights of b and h, and as tall as I

font = TTFont(FONT)
name = font.getBestCmap()[ord("l")]
right = LEFT + WIDE
pen = TTGlyphPen(None)
pen.moveTo((LEFT, LOW + ROUND))
pen.lineTo((LEFT, HIGH - ROUND))
pen.qCurveTo((LEFT, HIGH), (LEFT + ROUND, HIGH))
pen.lineTo((right - ROUND, HIGH))
pen.qCurveTo((right, HIGH), (right, HIGH - ROUND))
pen.lineTo((right, LOW + ROUND))
pen.qCurveTo((right, LOW), (right - ROUND, LOW))
pen.lineTo((LEFT + ROUND, LOW))
pen.qCurveTo((LEFT, LOW), (LEFT, LOW + ROUND))
pen.closePath()
font["glyf"][name] = pen.glyph()
font["hmtx"][name] = (right + 42, LEFT)
font.save(FONT)
