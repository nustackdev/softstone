"""The outlines: clean for every program that opens them, and inside the laws of weight in docs/laws.md."""
import math

import pytest
import shapely
from fontTools.pens.areaPen import AreaPen
from fontTools.pens.recordingPen import RecordingPen

from measure import LARGE, SMALL, Lines, shape, shares
from softstone_display.measures import BOLD

# Edges shorter than 3 units that rounding left in approved outlines: nobody can see them, and they are locked.
CRUMBS = {'R': 1, '¥': 1, '¶': 2, '¾': 2}
CRUMB = 1  # the shortest edge in the other weights

THIN = .80  # law 11: no stroke gets thinner than this share of the stem
FAT, FAT_SLANTED = 1.25, 1.35  # law 9: no spot gets thicker, where a curve meets a stem and where slants meet
SLANTED = 'kvwxyzAKMNRVWXYZ1247'
# Approved by eye outside the laws. A number may go back to the law, but not further away.
THIN_ALLOWED = {
    'e': .71,  # the level bar: three level strokes share the x-height
    'A': .79, '8': .79, 'M': .79,
}
FAT_ALLOWED = {
    'm': 1.31,  # two arches meet in the middle stem
    'f': 1.26, 't': 1.26, 'H': 1.26, 'P': 1.26, 'Q': 1.26,
    'w': 1.38, 'M': 1.36, 'N': 1.36, '4': 1.36,
}


def drawings(font):
    """(character, contours as lines, contours as the points that lie on them) of every glyph with an outline"""
    glyphs = font.getGlyphSet()
    for u, name in font.getBestCmap().items():
        lines, record = Lines(glyphs), RecordingPen()
        glyphs[name].draw(lines)
        glyphs[name].draw(record)
        points = []
        for kind, args in record.value:
            if kind == 'moveTo':
                points.append([])
            if args and args[-1] not in points[-1][:1]:  # the last point may repeat the first
                points[-1].append(args[-1])
        if points:
            yield chr(u), [shapely.LinearRing(c) for c in lines.contours], points


@pytest.mark.parametrize('kind', ['otf', 'ttf'])
def test_no_overlaps(fonts, kind):
    for character, rings, _ in drawings(fonts[kind]):
        assert all(ring.is_simple for ring in rings), f'{character} crosses itself'
        assert not any(a.intersects(b) for i, a in enumerate(rings) for b in rings[:i]), f'{character} overlaps'


@pytest.mark.parametrize('kind', ['otf', 'ttf'])
def test_no_stray_points(fonts, weight, kind):
    for character, _, contours in drawings(fonts[kind]):
        shortest = min(math.dist(a, b) for c in contours for a, b in zip(c, c[1:] + c[:1]))
        assert shortest >= (CRUMBS.get(character, 3) if weight is BOLD else CRUMB), character


@pytest.mark.parametrize('kind, black', [('otf', 1), ('ttf', -1)])
def test_direction(fonts, kind, black):
    """Outer contours run against the clock in the otf, with it in the ttf; white runs the other way."""
    glyphs, characters = fonts[kind].getGlyphSet(), fonts[kind].getBestCmap()
    for u, name in characters.items():
        pen = AreaPen(glyphs)
        glyphs[name].draw(pen)
        assert pen.value * black == pytest.approx(shape(fonts[kind], chr(u)).area, rel=.01), chr(u)


def test_bends_have_points_at_their_extremes(fonts):
    """Only the small corners of slants have none; there a point would help nobody."""
    for character, rings, contours in drawings(fonts['otf']):
        if character not in 'abcdeghijlmnopqrstuBCDEFGHIJLMNOPSTUZ0235689':
            continue
        x, y = zip(*(p for c in contours for p in c))
        ends = shapely.MultiLineString(rings).bounds
        assert (min(x), min(y), max(x), max(y)) == pytest.approx(ends, abs=.5), character


def test_the_ttf_has_the_same_form(fonts):
    """Its curves may leave the drawn ones by less than one font unit."""
    for (character, cubic, _), (_, quadratic, _) in zip(drawings(fonts['otf']), drawings(fonts['ttf'])):
        away = shapely.MultiLineString(cubic).hausdorff_distance(shapely.MultiLineString(quadratic))
        assert away < 1, character


def limits(w, character):
    """the least and the most a stroke may have. Bold is held to the laws. In the other weights the joints of a light
    letter weigh more against its thin stem, and the level strokes of a black one less: their limits are the forms that
    were judged at both ends, so that no later change leaves them unseen."""
    if w is BOLD:
        return (THIN_ALLOWED.get(character, THIN),
                FAT_ALLOWED.get(character, FAT_SLANTED if character in SLANTED else FAT))
    slanted = character in SLANTED
    return (w.at(.70 if character == 'e' else .76, regular=.74, black=.60),
            w.at(1.39 if slanted else 1.32, regular=1.43 if slanted else 1.40, black=1.32 if slanted else 1.27))


def test_weight(fonts, weight):
    outside = {}
    for character in SMALL + LARGE:
        thin, fat = (round(share, 2) for share in shares(fonts['otf'], character, weight))
        least, most = limits(weight, character)
        if thin < least or fat > most:
            outside[character] = thin, fat
    assert outside == {}
