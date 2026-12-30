"""Letters as pictures: outlines taken from the font files, with their pieces or the white between them in colour.

All places are given in units of the drawing: 72 to the x-height, x from the left edge of the letter, y up.

The fonts in specimen/fonts are counterexamples: a few letters each, drawn wrong on purpose to show what a law prevents.
They are kept as files only. Nothing builds them, and they are not part of softstone display."""
import html
from functools import cache
from itertools import count
from pathlib import Path

import uharfbuzz
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

from softstone_display.build import U as UNIT
from softstone_display.measures import BOLD, WEIGHTS, X_HEIGHT

HERE = Path(__file__).resolve().parent
FACES = {f'softstone-display-{w.name}': HERE.parent / f'fonts/otf/softstone-display-{w.name}.otf' for w in WEIGHTS}
DISPLAY = 'softstone-display-Bold'  # the pictures show Bold where they do not name another font
COUNTEREXAMPLES = {name: HERE / f'fonts/{name}.otf' for name in ('pointed', 'soft', 'knotted', 'starved', 'flying')}
FONTS = {name: TTFont(path) for name, path in (FACES | COUNTEREXAMPLES).items()}
FONT = FONTS[DISPLAY]
CHARACTERS = FONT.getBestCmap()

STEM, BEND, TAIL, SLANT = '#4680f1', '#9464ee', '#da4391', '#c24fc3'  # step 5 of cobalt, violet, pink, magenta
WORDS = {STEM: '#6a9df8', BEND: '#a888f3', TAIL: '#e671a7', SLANT: '#d376d2'}  # step 4, for words on the dark ground
DOT = TAIL
GROUND, INK, DIM = '#0f1826', '#eef2f7', '#33415a'


# ---------- reading the font
def outline(character, font=DISPLAY):
    """the outline as an svg path that starts at x = 0, and its width, bottom and top"""
    glyphs = FONTS[font].getGlyphSet()
    glyph = glyphs[FONTS[font].getBestCmap()[ord(character)]]
    bounds = BoundsPen(glyphs)
    glyph.draw(bounds)
    left, bottom, right, top = bounds.bounds
    path = SVGPathPen(glyphs, lambda v: f'{v:.2f}'.rstrip('0').rstrip('.'))
    glyph.draw(TransformPen(path, (1 / UNIT, 0, 0, -1 / UNIT, -left / UNIT, 0)))
    return path.getCommands(), (right - left) / UNIT, bottom / UNIT, top / UNIT


def sides(character, font=DISPLAY):
    """the white left and right of a letter, and its whole advance"""
    advance, left = FONTS[font]['hmtx'][CHARACTERS[ord(character)]]
    return left / UNIT, (advance - left) / UNIT - outline(character, font)[1], advance / UNIT


@cache
def shaper(font):
    return uharfbuzz.Font(uharfbuzz.Face(uharfbuzz.Blob.from_file_path(str(FACES[font]))))


def kerning(left, right, font=DISPLAY):
    """how much closer the font sets this pair. Asked from the shaper, so it is what a reader gets"""
    text = uharfbuzz.Buffer()
    text.add_str(left + right)
    text.guess_segment_properties()
    uharfbuzz.shape(shaper(font), text)
    return text.glyph_positions[0].x_advance / UNIT - sides(left, font)[2]


def gap(left, right):
    """the distance between two letters in a word, at their widest places"""
    return sides(left)[1] + sides(right)[0] + kerning(left, right)


# ---------- the pieces of a letter
def pieces(letter):
    """which part of a small letter is which piece: (left, bottom, right, top, colour) of the parts to colour"""
    width, stem, middle = outline(letter)[1], BOLD.stem, X_HEIGHT / 2
    low, high = -40, 110  # below and above everything
    bend = .62 * width

    def upright(x=0, bottom=0, top=X_HEIGHT):
        return x, bottom, x + stem, top, STEM

    right = width - stem
    round_left, round_right = (0, 0, bend, X_HEIGHT, BEND), (width - bend, 0, width, X_HEIGHT, BEND)
    shoulder, foot = (width - bend, middle, width, X_HEIGHT, BEND), (0, 0, bend, middle, BEND)
    tail = 0, low, width, -1, TAIL
    spot = 0, 76, width, high, DOT
    leg = BOLD.stem * .97  # of m
    cross, light = .13 * BOLD.width, .95 * stem  # of t and f: how far the bar stands out on the left, and their stem
    return {
        'n': [upright(), upright(right, top=middle), shoulder],
        'h': [upright(top=high), upright(right, top=middle), shoulder],
        'u': [upright(bottom=middle), upright(right), foot],
        'm': [(0, 0, leg, X_HEIGHT, STEM), (width / 2 - leg / 2, 0, width / 2 + leg / 2, X_HEIGHT, STEM),
              (width - leg, 0, width, middle, STEM), (width - 40, middle, width, X_HEIGHT, BEND)],
        'a': [upright(right), round_left],
        'd': [upright(right, top=high), round_left],
        'q': [upright(right, bottom=low), round_left],
        'b': [upright(top=high), round_right],
        'p': [upright(bottom=low), round_right],
        'g': [upright(right, bottom=-1), round_left, tail],
        'y': [upright(right, bottom=-1), upright(bottom=middle), foot, tail],
        'o': [(0, -3, width, 76, BEND)],
        'c': [(0, -3, 38, 76, BEND)],
        'e': [(0, -3, 38, 76, BEND), (37, 45, width, 76, BEND)],
        's': [(0, middle, 30, 76, BEND), (width - 30, -3, width, middle, BEND)],
        'i': [(0, 0, width, 75, STEM), spot],
        'j': [(0, -1, width, 75, STEM), tail, spot],
        'l': [(0, 28, width, high, STEM), (0, 0, width, 28, TAIL)],
        't': [(cross, 28, cross + light, high, STEM), (0, 0, width, 28, TAIL)],
        'f': [(cross, 0, cross + light, 78, STEM), (0, 78, width, high, TAIL)],
        'r': [upright(), (stem, 0, width, X_HEIGHT, TAIL)],
        'k': [upright(top=high), (stem, 0, width, X_HEIGHT, SLANT)],
        'v': [(0, 0, width, X_HEIGHT, SLANT)],
        'w': [(0, 0, width, X_HEIGHT, SLANT)],
        'x': [(0, 0, width, X_HEIGHT, SLANT)],
        'z': [(0, 16, width, 56, SLANT)],
    }[letter]


def only(letter, *colours):
    """the parts of a letter in these colours"""
    return [part for part in pieces(letter) if part[4] in colours]


# ---------- pictures
_clip = count()


def letters(items, space=16, label='', extra='', full_height=False):
    """One svg with letters side by side.

    items: (letter, parts to colour, ink) or (letter, parts, ink, font). extra: svg drawn on top.
    full_height: room for the highest and lowest letters, so that several pictures stand on one line."""
    x, body = 0, ''
    bottom, top = (-33, 106) if full_height else (0, X_HEIGHT)
    for letter, parts, ink, *font in items:
        path, width, low, high = outline(letter, *font)
        bottom, top = min(bottom, low), max(top, high)
        body += f'<g transform="translate({x:.2f} 0)"><path d="{path}" fill="{ink}"/>'
        for a, b, c, d, colour in parts:
            name = f'c{next(_clip)}'
            body += (f'<clipPath id="{name}"><rect x="{a:.2f}" y="{-d:.2f}" width="{c - a:.2f}" height="{d - b:.2f}"/>'
                     f'</clipPath><path clip-path="url(#{name})" d="{path}" fill="{colour}"/>')
        body += '</g>'
        x += width + space
    return _svg(-2, -top - 2, x - space + 4, top - bottom + 4, body + extra, label or ''.join(i[0] for i in items))


def white(word, kerned=True, font=DISPLAY, colour=TAIL):
    """a word as the font sets it, with the white between its letters coloured up to the x-height"""
    x, bottom, top, placed = 0, 0, X_HEIGHT, []
    for before, letter in zip([None, *word], word):
        path, width, low, high = outline(letter, font)
        left, _, advance = sides(letter, font)
        if kerned and before:
            x += kerning(before, letter, font)
        placed.append((path, x + left, x + left + width))
        bottom, top, x = min(bottom, low), max(top, high), x + advance
    under = 11  # how far the colour runs under the letters, to fill the white their round sides leave
    body = ''.join(f'<rect x="{end - under:.2f}" y="{-X_HEIGHT}" width="{start - end + 2 * under:.2f}" '
                   f'height="{X_HEIGHT}" fill="{colour}"/>' for (_, _, end), (_, start, _) in zip(placed, placed[1:]))
    body += ''.join(f'<path transform="translate({start:.2f} 0)" d="{path}" fill="{INK}"/>'
                    for path, start, _ in placed)
    return _svg(placed[0][1] - 2, -top - 2, placed[-1][2] - placed[0][1] + 4, top - bottom + 4, body, word)


def _svg(x, y, width, height, body, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x:.1f} {y:.1f} {width:.1f} {height:.1f}" role="img" '
            f'aria-label="{html.escape(label)}">{body}</svg>')


def view_box(svg):
    """left, top, width, height"""
    return [float(v) for v in svg.split('viewBox="')[1].split('"')[0].split()]


def save(rows, path, scale=2, margin=36):
    """a file for the docs: these pictures under each other on the dark ground"""
    boxes = [view_box(row) for row in rows]
    width, y, body = max(b[2] for b in boxes) + 2 * margin, margin, ''
    for row, (_, _, w, h) in zip(rows, boxes):
        body += row.replace('<svg ', f'<svg x="{margin}" y="{y:.1f}" width="{w}" height="{h}" ', 1)
        y += h + margin / 2
    y += margin / 2
    path.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{width * scale:.0f}" height="{y * scale:.0f}" '
                    f'viewBox="0 0 {width:.1f} {y:.1f}"><rect width="100%" height="100%" fill="{GROUND}"/>'
                    f'{body}</svg>\n')
