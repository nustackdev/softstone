"""How thick the strokes of a letter are, measured on the font: uv run python tests/measure.py [font.otf]

thin is the thinnest place that holds the letter together, fat the largest circle that fits into it. Both are shares of
the stem, so they can be held against the laws of weight in docs/laws.md."""
import sys
from pathlib import Path

import shapely
from fontTools.pens.basePen import BasePen
from fontTools.ttLib import TTFont

from softstone_display.build import U
from softstone_display.measures import BOLD, WEIGHTS

SMALL = 'abcdefghijklmnopqrstuvwxyz'
LARGE = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
STEPS = 24  # straight lines for one curve: less than .1 font unit beside it


class Lines(BasePen):
    """An outline as closed lines of points."""

    def __init__(self, glyphs):
        super().__init__(glyphs)
        self.contours = []

    def _moveTo(self, p):
        self.contours.append([p])

    def _lineTo(self, p):
        self.contours[-1].append(p)

    def _curveToOne(self, b, c, d):
        a = self.contours[-1][-1]
        for t in (i / STEPS for i in range(1, STEPS + 1)):
            m = 1 - t
            self.contours[-1].append(tuple(m ** 3 * a[k] + 3 * m * m * t * b[k] + 3 * m * t * t * c[k] + t ** 3 * d[k]
                                           for k in (0, 1)))


def shape(font, character):
    """the black of a character, in font units"""
    glyphs = font.getGlyphSet()
    lines = Lines(glyphs)
    glyphs[font.getBestCmap()[ord(character)]].draw(lines)
    black = shapely.Polygon()
    for contour in lines.contours:
        black ^= shapely.Polygon(contour).buffer(0)  # a contour inside another one is white
    return black


def fat(black):
    """the largest circle that fits into the black"""
    return 2 * shapely.maximum_inscribed_circle(black, tolerance=.05).length


def thin(black):
    """the thinnest place: take the same from all sides until a part breaks off or is gone"""
    def parts(margin):
        rest = black.buffer(-margin)
        polygons = [] if rest.is_empty else getattr(rest, 'geoms', [rest])
        return len(polygons), sum(len(p.interiors) for p in polygons)

    whole, high = parts(0), 1
    while parts(high) == whole:
        high += 1
    low = high - 1
    while high - low > .05:
        middle = (low + high) / 2
        low, high = (middle, high) if parts(middle) == whole else (low, middle)
    return 2 * low


def shares(font, character, w=BOLD):
    """(thin, fat) of a letter or figure as shares of its stem"""
    stem = (w.stem if character in SMALL else w.cap_stem) * U
    black = shape(font, character)
    return thin(black) / stem, fat(black) / stem


if __name__ == '__main__':
    bold = Path(__file__).resolve().parents[1] / 'fonts/otf/softstone-display-Bold.otf'
    path = sys.argv[1] if len(sys.argv) > 1 else bold
    font = TTFont(path)
    weight = next(w for w in WEIGHTS if w.number == font['OS/2'].usWeightClass)
    print('   thin  fat')
    for character in SMALL + LARGE:
        print(character, ' {:.2f}  {:.2f}'.format(*shares(font, character, weight)))
