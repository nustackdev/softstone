"""Draws the fonts and writes them to fonts/otf, fonts/ttf and fonts/woff2.

    uv run python -m softstone_display.build                          all five weights
    uv run python -m softstone_display.build Regular Black            only the named ones
    uv run python -m softstone_display.build --to /tmp/mine Regular   the same into another folder

The otf holds the curves as they were drawn, rounded to font units. The ttf is made from the rounded otf outlines, the
woff2 is the ttf, compressed. The same sources give the same bytes, so a font only changes when the design or VERSION
does."""
import argparse
import calendar
import math
import sys
from pathlib import Path

from fontTools.agl import UV2AGL
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.fontBuilder import FontBuilder
from fontTools.misc.timeTools import timestampSinceEpoch
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.roundingPen import RoundingPen
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont, newTable
from fontTools.ttLib.tables.O_S_2f_2 import Panose
from fontTools.ttLib.tables.ttProgram import Program

# Importing a module registers its glyphs, so capitals and lowercase are needed here too.
from . import VERSION, capitals, code, figures, lowercase, marks, maths, signs, spacing  # noqa: F401
from .measures import CAP_HEIGHT, WEIGHTS, X_HEIGHT
from .pen import GLYPHS, Outline
from .pieces import box

FAMILY = 'softstone display'
FILE = FAMILY.replace(' ', '-')  # for files and PostScript names, which cannot hold a space
COPYRIGHT = 'Copyright 2026 Gor Arakelyan (https://github.com/nustackdev/softstone)'
LICENSE = ('This Font Software is licensed under the SIL Open Font License, Version 1.1. '
           'This license is available with a FAQ at: https://openfontlicense.org')
LICENSE_URL = 'https://openfontlicense.org'
DATE = 2026, 12, 24  # of the release, for the date fields of the files; the clock would make every build different
OUT = Path(__file__).resolve().parents[2] / 'fonts'
SETS = [marks, maths, code, signs, figures, spacing]  # the first one that names a pair decides its kerning

EM = 1000
U = 7.2  # font units in one unit of the drawing
# One line is 1.18 em. Another value moves every text in its box, so change it only when that is approved.
ASCENT, DESCENT = 930, -250
# Raised and lowered text, for programs that scale it: size and height are those of ² next to 2.
SMALL, RAISED, LOWERED = 600, 331, 140
# How far a curve of the ttf may leave the drawn one, in font units. Rounding to whole units comes on top, so the real
# distance can be larger. The tests allow less than 1, which is 1/25 of a pixel at 40 px.
TOLERANCE = .5


# ---------- glyphs
def glyph_name(ch):
    """the usual name, or uni and the code. AGL also has names like H18533, which say nothing, so they are not used"""
    name = UV2AGL.get(ord(ch), '')
    return name if name.isalpha() else f'uni{ord(ch):04X}'


def notdef(w):
    """what stands for a character the font does not have: an empty box, thin, so it is not taken for a letter"""
    width, line = 50, w.stem / 2
    outline = Outline(box(0, 0, width, CAP_HEIGHT, w.inner_corner))
    return outline.cut(box(line, line, width - line, CAP_HEIGHT - line, w.inner_corner / 2)), width


def sides():
    """The white left and right of every glyph, from the SIDES tables. Every glyph stands in exactly one of them."""
    out = {}
    for module in SETS:
        for characters, white in module.SIDES.items():
            for ch in characters.split():
                if ch in out:
                    raise ValueError(f'{ch} stands twice in SIDES, the second time in {module.__name__}')
                out[ch] = white
    missing, unknown = [c for c in GLYPHS if c not in out], [c for c in out if c not in GLYPHS]
    if missing:
        raise ValueError(f'no white for {" ".join(missing)}: add left and right to SIDES, for letters in spacing.py, '
                         'for figures and signs in the module that draws them')
    if unknown:
        raise ValueError(f'SIDES names glyphs nobody draws: {" ".join(unknown)}')
    return out


def draw(w):
    """every glyph of a weight in font units: {name: (outline as a RecordingPen, advance)}"""
    white = {glyph_name(ch): both for ch, both in sides().items()}
    drawings = {glyph_name(ch): drawing for ch, drawing in GLYPHS.items()}
    out = {'space': (RecordingPen(), round(spacing.WORD * w.word_white * U))}
    for name, drawing in [('.notdef', notdef), *drawings.items()]:
        outline, width = drawing(w)
        outline.path.simplify(fix_winding=True, clockwise=False)
        left, right = (w.share_of(w.white, v) for v in white.get(name, (spacing.CAP_STEM, spacing.CAP_STEM)))
        record = RecordingPen()
        outline.path.draw(TransformPen(RoundingPen(record), (U, 0, 0, U, left * U, 0)))
        out[name] = without_crumbs(record), round((left + width + right) * U)
    return {'.notdef': out.pop('.notdef')} | out


def without_crumbs(record):
    """the same outline without the lines and handles that have no length after rounding"""
    out, here = RecordingPen(), None
    for kind, points in record.value:
        if kind == 'qCurveTo':
            *handles, end = points
            handles = [p for p, before in zip(handles, [here, *handles]) if p not in (before, end)]
            kind, points = ('qCurveTo', (*handles, end)) if handles else ('lineTo', (end,))
        if kind == 'lineTo' and points[0] == here:
            continue
        out.value.append((kind, points))
        here = points[-1] if points else None
    return out


def whole(handle, beside):
    """A handle on whole units, where the curve best keeps its direction.

    beside: the points of the outline it belongs to, two at most. The nearest place would turn a short handle by a few
    degrees, and a smooth line would get a corner there."""
    def error(place):
        turn = 0
        for x, y in beside:
            (ax, ay), (bx, by) = [(q[0] - x, q[1] - y) for q in (handle, place)]
            turn += abs(math.atan2(ax * by - ay * bx, ax * bx + ay * by)) if (bx, by) != (0, 0) else math.pi
        return turn + .01 * math.dist(place, handle)  # half a degree is worth about one unit of distance

    x, y = handle
    return min(((a, b) for a in (math.floor(x), math.ceil(x)) for b in (math.floor(y), math.ceil(y))), key=error)


def quadratic(record):
    """the outline in the curves of truetype, the other way round, as truetype wants it"""
    curves, rounded, glyph = RecordingPen(), RecordingPen(), TTGlyphPen(None)
    record.replay(Cu2QuPen(curves, TOLERANCE, reverse_direction=True))
    here = None
    for kind, points in curves.value:
        if kind == 'qCurveTo':
            *handles, end = points
            last = len(handles) - 1
            points = (*(whole(p, [here] * (i == 0) + [end] * (i == last)) for i, p in enumerate(handles)), end)
        rounded.value.append((kind, points))
        here = points[-1] if points else None
    without_crumbs(rounded).replay(glyph)
    return glyph.glyph()


# ---------- kerning
def pairs(w):
    """the kerning as {(left, right): font units}"""
    out = {}
    for module in SETS:
        for lefts, rights, value in module.KERN:
            unknown = [c for c in f'{lefts} {rights}'.split() if c not in GLYPHS]
            if unknown:
                raise ValueError(f'KERN in {module.__name__} names glyphs nobody draws: {" ".join(unknown)}')
            for pair in ((glyph_name(a), glyph_name(b)) for a in lefts.split() for b in rights.split()):
                out.setdefault(pair, round(w.share_of(w.kerning, value) * U))
    return {pair: value for pair, value in out.items() if value}


def classes(kern, side):
    """the glyphs that kern alike when they stand on this side (0 left, 1 right), as [[name, ...], ...]"""
    values = {}
    for pair, value in kern.items():
        values.setdefault(pair[side], set()).add((pair[1 - side], value))
    alike = {}
    for name, row in values.items():
        alike.setdefault(frozenset(row), []).append(name)
    return list(alike.values())


def features(w):
    """The kerning as feature code. The classes are worked out from the pairs, so no pair can change in them.

    Everything goes into one table of classes. Split up it is smaller in the otf, but larger in the woff2."""
    kern = pairs(w)
    lefts, rights = classes(kern, 0), classes(kern, 1)
    return '\n'.join([
        'languagesystem DFLT dflt;',
        'languagesystem latn dflt;',
        *(f'@{side}_{group[0]} = [{" ".join(group)}];' for side, groups in (('left', lefts), ('right', rights))
          for group in groups),
        'feature kern {',
        *(f'pos @left_{a[0]} @right_{b[0]} {kern[a[0], b[0]]};' for a in lefts for b in rights
          if (a[0], b[0]) in kern),
        '} kern;'])


# ---------- the font
def names(w):
    """Systems link four styles at most to a family: regular, italic, bold, bold italic. Another weight is a family of
    its own for them, and names the real family and style in two more fields."""
    linked = w.name in ('Regular', 'Bold')
    out = {
        'copyright': COPYRIGHT,
        'familyName': FAMILY if linked else f'{FAMILY} {w.name}',
        'styleName': w.name if linked else 'Regular',
        'uniqueFontIdentifier': f'{VERSION};{FILE}-{w.name}',
        'fullName': f'{FAMILY} {w.name}',
        'version': f'Version {VERSION}',
        'psName': f'{FILE}-{w.name}',
        'licenseDescription': LICENSE,
        'licenseInfoURL': LICENSE_URL,
    }
    return out if linked else out | {'typographicFamily': FAMILY, 'typographicSubfamily': w.name}


def font(w, truetype=False):
    """the font of a weight as a TTFont, with cubic curves (otf) or quadratic ones (ttf)"""
    drawn = draw(w)
    fb = FontBuilder(EM, isTTF=truetype)
    fb.setupGlyphOrder(list(drawn))
    fb.setupCharacterMap({ord(c): glyph_name(c) for c in GLYPHS} | {0x20: 'space', 0xA0: 'space'})
    if truetype:
        shapes = {name: quadratic(record) for name, (record, _) in drawn.items()}
        fb.setupGlyf(shapes)
        # The left side as the glyph itself states it. With any other number freetype moves the glyph sideways.
        starts = {name: getattr(shape, 'xMin', 0) for name, shape in shapes.items()}
    else:
        shapes, starts = {}, {}
        for name, (record, advance) in drawn.items():
            pen = T2CharStringPen(advance, None)
            record.replay(pen)
            shapes[name] = pen.getCharString()
            pen = BoundsPen(None)
            record.replay(pen)
            starts[name] = round(pen.bounds[0]) if pen.bounds else 0
        fb.setupCFF(f'{FILE}-{w.name}', {'FullName': f'{FAMILY} {w.name}', 'FamilyName': FAMILY, 'Weight': w.name,
                                           'version': VERSION, 'Notice': COPYRIGHT}, shapes, {})
    fb.setupHorizontalMetrics({name: (advance, starts[name]) for name, (_, advance) in drawn.items()})
    fb.setupHorizontalHeader(ascent=ASCENT, descent=DESCENT, lineGap=0)
    fb.setupNameTable(names(w), mac=False)

    # The line under a text has the height and weight of _. The line through it crosses the middle of the small letters.
    line_bottom, line_top = (round(y * U) for y in signs.underline(w))
    line = line_top - line_bottom

    bold = w.name == 'Bold'
    panose = Panose()
    panose.bFamilyType, panose.bSerifStyle, panose.bWeight = 2, 11, w.number // 100 + 1  # text, sans serif, weight
    fb.setupOS2(
        version=4,
        usWeightClass=w.number,
        fsType=0,  # no limit: a document may hold the font, as its license says
        fsSelection=(1 << 5 if bold else 1 << 6) | 1 << 7,  # bold or regular, and: use the typographic line metrics
        achVendID='NUST',
        panose=panose,
        sTypoAscender=ASCENT, sTypoDescender=DESCENT, sTypoLineGap=0, usWinAscent=ASCENT, usWinDescent=-DESCENT,
        sxHeight=round(X_HEIGHT * U), sCapHeight=round(CAP_HEIGHT * U),
        yStrikeoutSize=line, yStrikeoutPosition=round((X_HEIGHT * U + line) / 2),
        ySubscriptXSize=SMALL, ySubscriptYSize=SMALL, ySubscriptYOffset=LOWERED,
        ySuperscriptXSize=SMALL, ySuperscriptYSize=SMALL, ySuperscriptYOffset=RAISED)
    fb.setupPost(underlinePosition=line_top, underlineThickness=line)
    out = fb.font
    # What the font says it can write. Windows wants a code page to use it for latin text, and π and μ are not greek.
    os2 = out['OS/2']
    os2.setUnicodeRanges(os2.getUnicodeRanges() - {7})
    os2.setCodePageRanges({0})
    date = timestampSinceEpoch(calendar.timegm((*DATE, 0, 0, 0)))
    head = out['head']
    head.created, head.modified, head.fontRevision, head.macStyle = date, date, float(VERSION), int(bold)
    head.flags = 0b11  # the baseline is at 0, every outline starts at its left side

    meta = out['meta'] = newTable('meta')
    meta.data = {'dlng': 'Latn', 'slng': 'Latn'}  # made for the latin script, and holds it
    addOpenTypeFeaturesFromString(out, features(w))
    # Else the bytes depend on whether harfbuzz is installed, and it is needed only for the tests.
    out.cfg['fontTools.ttLib.tables.otBase:USE_HARFBUZZ_REPACKER'] = False
    if truetype:
        smooth(out)
    return out


def smooth(ttf):
    """No hints: the shapes stay as drawn and are only smoothed, in both directions, at every size."""
    ttf['gasp'] = gasp = newTable('gasp')
    gasp.version, gasp.gaspRange = 1, {0xFFFF: 0b1111}
    ttf['prep'] = prep = newTable('prep')
    prep.program = Program()
    prep.program.fromAssembly(['PUSHW[ ]', '511', 'SCANCTRL[ ]', 'PUSHB[ ]', '4', 'SCANTYPE[ ]'])  # drop no thin part
    ttf['maxp'].maxStackElements = 1


def write(w, folder=OUT):
    """the three files of a weight"""
    files = [folder / kind / f'{FILE}-{w.name}.{kind}' for kind in ('otf', 'ttf', 'woff2')]
    for file in files:
        file.parent.mkdir(parents=True, exist_ok=True)
    otf, ttf, woff2 = files
    font(w).save(otf)
    font(w, truetype=True).save(ttf)
    web = TTFont(ttf, recalcTimestamp=False)
    web.flavor = 'woff2'
    web.save(woff2)
    return files


def main():
    parser = argparse.ArgumentParser(description='Draws the fonts.')
    parser.add_argument('weights', nargs='*', metavar='weight', help=' '.join(w.name for w in WEIGHTS))
    parser.add_argument('--to', type=Path, help='another folder than fonts/')
    chosen = parser.parse_args()
    unknown = set(chosen.weights) - {w.name for w in WEIGHTS}
    if unknown:
        sys.exit(f'no weight {" ".join(sorted(unknown))}, there are {" ".join(w.name for w in WEIGHTS)}')
    for w in [w for w in WEIGHTS if w.name in chosen.weights or not chosen.weights]:
        for file in write(w, chosen.to or OUT):
            print(f'{file if chosen.to else file.relative_to(OUT.parent)}  {file.stat().st_size / 1000:.1f} kB')


if __name__ == '__main__':
    main()
