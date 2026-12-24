"""Punctuation and signs: quiet helpers, made from the same pieces as the letters. Every dot is the dot of i.

The first part holds what all signs share. figures, code, maths and marks take it from here."""
import math

import pathops

from .measures import ASCENDER, CAP_HEIGHT, DESCENDER, OVERSHOOT
from .pen import Outline, flipped, glyph
from .pieces import arm_end, bowl, box, dot, ring, stroke

DOT = 10.1  # half of the dot
DOT_GAP = 2 * DOT + 10.5  # where the stroke over a dot starts; the white between them is the one of i
MATHS_MIDDLE = 45.5  # + = × and the arrows: between the middle of the small letters and that of the figures
BRACKET_TOP, BRACKET_BOTTOM = ASCENDER + 1, DESCENDER - 1  # brackets and slashes hold capitals and tails


# ---------- shared parts
def level_bar(width, middle, thickness, corner=None, left=0):
    """a level stroke: hyphen, plus, equals, the bars of the money signs"""
    corner = .44 * thickness if corner is None else corner
    return box(left, middle - thickness / 2, left + width, middle + thickness / 2, corner)


def oval(left, bottom, right, top, lower, upper=None):
    """A box with a bend on every corner. lower, upper: the bends at the foot and at the top, as (across, along)."""
    upper = upper or lower
    return [(left, bottom, lower), (left, top, flipped(upper)), (right, top, upper), (right, bottom, flipped(lower))]


def short_strokes(middle, thickness, bottom, top, reach, corner):
    """what makes a letter money, as in $: a short upright stroke over the top of it and one under its foot"""
    left, right = middle - thickness / 2, middle + thickness / 2
    return box(left, top - 6, right, top + reach, corner), box(left, bottom - reach, right, bottom + 6, corner)


def edges(middle, thickness):
    """both sides of a stroke"""
    return middle - thickness / 2, middle + thickness / 2


def crossings(xs, ys):
    """every place where one of the upright edges xs meets one of the level edges ys: the places to weld"""
    return [(x, y) for x in xs for y in ys]


def placed(outline, middle):
    """moves an outline to x = 0 and its middle to this height; returns it with its width, as a glyph does"""
    left, bottom, right, top = outline.bounds
    return outline.shift(-left, middle - (bottom + top) / 2), right - left


def glyph_pair(left, right):
    """registers the function below it for the left sign, and its mirror image for the right one"""
    def register(draw):
        def draw_mirrored(w):
            outline, width = draw(w)
            return outline.mirror(width), width
        glyph(left)(draw)
        glyph(right)(draw_mirrored)
        return draw
    return register


# ---------- dots and commas
def comma_shape(x, y, size=1):
    """comma and curly quote: the dot of i, its right side runs on into a short flat tail"""
    half = DOT * size
    return [(x, y + .3 * size, (.47 * half, .8 * half)),  # the dot
            (x, y + 2 * half, (half, half)),
            (x + 2 * half, y + 2 * half, (half, half)),
            (x + 2 * half, y + 3 * size, (4 * size, 9 * size)),  # the tail
            (x + 13.2 * size, y - 15.5 * size, 4.8 * size),
            (x + .8 * size, y - 15.5 * size, 4.8 * size),
            (x + 7.9 * size, y + .3 * size, (3.6 * size, 5 * size))]


UPPER_DOT = 43  # the foot of the upper dot in : and ;
CENTRED_DOT = 39  # the middle of · and •: a touch over the middle of the small letters


@glyph('.')
def period(w):
    return Outline(dot(0, 0, DOT)), 2 * DOT


@glyph(':')
def colon(w):
    return Outline(dot(0, 0, DOT), dot(0, UPPER_DOT, DOT)), 2 * DOT


@glyph('·')
def periodcentered(w):
    return Outline(dot(0, CENTRED_DOT - DOT, DOT)), 2 * DOT


@glyph('•')
def bullet(w):
    half = 15.5
    return Outline(dot(0, CENTRED_DOT - half, half)), 2 * half


@glyph('…')
def ellipsis(w):
    step = 33
    return Outline(*(dot(i * step, 0, DOT) for i in range(3))), 2 * step + 2 * DOT


@glyph(',')
def comma(w):
    return Outline(comma_shape(0, 0)), 2 * DOT


@glyph(';')
def semicolon(w):
    return Outline(comma_shape(0, 0), dot(0, UPPER_DOT, DOT)), 2 * DOT


# ---------- quotes
QUOTE = .94  # curly quotes are commas, a little smaller
QUOTE_WIDTH = 2 * DOT * QUOTE
QUOTE_STEP = 27.5  # from one comma of a double quote to the next
QUOTE_BOTTOM = ASCENDER - QUOTE_WIDTH  # the foot of the dot; its top is level with the ascender
QUOTE_TAIL = QUOTE_BOTTOM - 15.5 * QUOTE  # the end of the tail


@glyph('’')
def quoteright(w):
    return Outline(comma_shape(0, QUOTE_BOTTOM, QUOTE)), QUOTE_WIDTH


@glyph('”')
def quotedblright(w):
    return (Outline(comma_shape(0, QUOTE_BOTTOM, QUOTE), comma_shape(QUOTE_STEP, QUOTE_BOTTOM, QUOTE)),
            QUOTE_STEP + QUOTE_WIDTH)


@glyph('‘')
def quoteleft(w):
    outline, width = quoteright(w)
    return outline.turn(width, ASCENDER + QUOTE_TAIL), width


@glyph('“')
def quotedblleft(w):
    outline, width = quotedblright(w)
    return outline.turn(width, ASCENDER + QUOTE_TAIL), width


def wedge(middle, bottom, top, foot_width, top_width, corner=7):
    """a stem that gets narrower towards its foot: ! and the straight quotes"""
    return [(middle - foot_width / 2, bottom, corner * .85),
            (middle - top_width / 2, top, corner),
            (middle + top_width / 2, top, corner),
            (middle + foot_width / 2, bottom, corner * .85)]


def straight_quote(middle):
    return wedge(middle, 70, ASCENDER, 13, 16.8)


@glyph("'")
def quotesingle(w):
    return Outline(straight_quote(8.75)), 17.5


@glyph('"')
def quotedbl(w):
    return Outline(straight_quote(8.75), straight_quote(35.25)), 44


# ---------- ! and ?
@glyph('!')
def exclam(w):
    return Outline(dot(0, 0, DOT), wedge(DOT, DOT_GAP, CAP_HEIGHT, 16, 20.2, 8.4)), 2 * DOT


@glyph('?')
def question(w):
    """one stroke: an arm, the bend, and back to a short stem over the dot"""
    width, stem, bar = 56, 19, 16.6
    foot = 25  # the middle of the short stem and of the dot
    right, top = width - stem / 2, CAP_HEIGHT + OVERSHOOT - bar / 2
    line = [(0, top, 0), (right, top, (32, 20)), (right, 63, (13, 15)), (foot, 50, (15, 13)), (foot, DOT_GAP, 0)]
    return Outline(stroke(line, [bar, stem, 17.5, stem], arm_end(bar), (7.6, 7.6)), dot(foot - DOT, 0, DOT)), width


# ---------- brackets: one height, one weight, the right ones are mirrored
BRACKET_MIDDLE = (BRACKET_TOP + BRACKET_BOTTOM) / 2


@glyph_pair('(', ')')
def parenleft(w):
    """straight in the middle, bent at both ends; the ends are cut level"""
    width, stem = 31, 16.8
    end, back = width - 9.6, stem / 2
    line = [(end, BRACKET_TOP, 0),
            (back, BRACKET_MIDDLE + 32, (30, 30)), (back, BRACKET_MIDDLE - 32, (30, 30)),
            (end, BRACKET_BOTTOM, 0)]
    return Outline(stroke(line, [stem, stem, stem], level_ends=True)), width


@glyph_pair('[', ']')
def bracketleft(w):
    width, stem, bar = 30, 16.8, 14.4
    top, bottom = BRACKET_TOP - bar / 2, BRACKET_BOTTOM + bar / 2
    line = [(width, top, 0), (stem / 2, top, 6), (stem / 2, bottom, 6), (width, bottom, 0)]
    return Outline(stroke(line, [bar, stem, bar], (6, 6), (6, 6))), width


@glyph_pair('{', '}')
def braceleft(w):
    """two equal halves: an arm, a bend into the stem, a bend out to the point"""
    width, stem, bar = 44, 16.4, 14.4
    middle, top = 22.5, BRACKET_TOP - bar / 2
    upper = [(width, top, 0), (middle, top, (13, 22)), (middle, BRACKET_MIDDLE, (13, 15)), (0, BRACKET_MIDDLE, 0)]
    lower = [(x, 2 * BRACKET_MIDDLE - y, corner) for x, y, corner in upper]
    halves = [stroke(line, [bar, stem, bar], (6, 6), (6, 6)) for line in (upper, lower)]
    left, right = edges(middle, stem)
    return Outline(*halves, box(left, BRACKET_MIDDLE - 24, right, BRACKET_MIDDLE + 24, 0)), width


@glyph('/')
def slash(w):
    width, flat = 50, 17  # flat: how wide the stroke is on a level line
    return Outline([(0, BRACKET_BOTTOM, 7), (width - flat, BRACKET_TOP, 7),
                    (width, BRACKET_TOP, 7), (flat, BRACKET_BOTTOM, 7)]), width


# ---------- lines
@glyph('-')
def hyphen(w):
    return Outline(level_bar(33, 40, 15.8)), 33


@glyph('–')
def endash(w):
    return Outline(level_bar(54, 41.5, 15.2)), 54


@glyph('—')
def emdash(w):
    return Outline(level_bar(96, 40, 15.2)), 96


@glyph('_')
def underscore(w):
    return Outline(level_bar(60, -19, 14)), 60


# ---------- + = × and the arrow
def cross(size, stem, bar, middle, inner_corner=2.6, corner=6.6):
    """two strokes of the same length that cross in the middle"""
    left, right = edges(size / 2, stem)
    bottom, top = edges(middle, bar)
    half = [(left, top, inner_corner), (left, middle + size / 2, corner), (right, middle + size / 2, corner),
            (right, top, inner_corner), (size, top, corner), (size, bottom, corner)]
    return Outline(half + [(size - x, 2 * middle - y, r) for x, y, r in half])


@glyph('+')
def plus(w):
    return cross(62, 16.8, 15.4, MATHS_MIDDLE), 62


EQUAL_BAR = 14.8
EQUAL_GAP = 13.8  # from the middle of = to the middle of each bar


@glyph('=')
def equal(w):
    return Outline(*(level_bar(60, MATHS_MIDDLE + y, EQUAL_BAR) for y in (EQUAL_GAP, -EQUAL_GAP))), 60


@glyph('×')
def multiply(w):
    return placed(cross(66, 16.4, 16.4, 0).rotate(45), MATHS_MIDDLE)


ARROW_BAR, ARROW_ARM = 14.8, 15.2  # how thick the bar and the two arms of the head are


def arrow_head(tip, middle, bar=ARROW_BAR, half_height=28.5, upper=ARROW_ARM, lower=ARROW_ARM):
    """The head of every arrow, looking right, and the two places where the bar meets it, to be welded.

    upper, lower: how thick its two arms are. The tip is blunt, like that of v."""
    x = tip + 1.6 - ARROW_ARM * .5 ** .5
    line = [(x - half_height, middle + half_height, 0), (x, middle, -2.5), (x - half_height, middle - half_height, 0)]
    places = [(x - upper * .5 ** .5 - bar / 2, middle + bar / 2), (x - lower * .5 ** .5 - bar / 2, middle - bar / 2)]
    return stroke(line, [upper, lower], (6, 6), (6, 6)), places


def arrow(length=80, bar=ARROW_BAR, upper=ARROW_ARM, lower=ARROW_ARM):
    """the one arrow, looking right, its middle at y = 0. The others are this one, turned"""
    head, places = arrow_head(length, 0, bar, upper=upper, lower=lower)
    return Outline(level_bar(length - 8, 0, bar), head).weld(2.4, *places)


@glyph('→')
def arrowright(w):
    return arrow().shift(0, MATHS_MIDDLE), 80


# ---------- the big ones
@glyph('&')
def ampersand(w):
    """The loop form, on one straight slant that runs from the top left to the foot on the right.

    The upper counter is the one of 8, a little smaller, and its right wall is lighter. At the left waist two rounds
    meet in one small notch, as in 8."""
    left, right, low_left = 17.1, 56.1, 9.3
    top, bottom = CAP_HEIGHT + OVERSHOOT - 15.6 / 2, 15.6 / 2 - OVERSHOOT
    line = [(80, 0, 0), (left, 66, (14, 12)),  # up the slant
            (left, top, (14, 19)), (right, top, (19, 14)), (right, 65, (11, 13)),  # round the upper counter
            (low_left, 45, (14, 12)), (low_left, bottom, (22, 22)),  # back and round the lower one
            (52, bottom, (22, 18)), (80, 46, 0)]  # up to the arm
    thickness = [17.8, 17.4, 15.6, 17.4, 16, 18.6, 15, 15.6]
    outline = Outline(stroke(line, thickness, (7.2, 7.2), (7.2, 7.2), level_ends=True))
    outline.add(box(left, 56, right, CAP_HEIGHT - 8, 6)).cut(oval(24.8, 60.4, 49.2, 82.4, (12.2, 11)))

    def waist(*closing):
        """the left contour from the upper round down to the lower one, closed by a few more points"""
        path = pathops.Path()
        pen = path.getPen()
        pen.moveTo((8.4, 76.5))
        pen.curveTo((8.4, 67.4), (10.1, 60.3), (13.05, 55))
        pen.curveTo((14.05, 53.2), (13.8, 51.35), (12.2, 50.3))
        pen.curveTo((4.4, 45.2), (0, 40.9), (0, 31))
        for point in closing:
            pen.lineTo(point)
        pen.closePath()
        return path

    outline.cut(waist((-6, 31), (-6, 76.5)))  # everything outside the contour goes
    outline.add(waist((9, 31), (14, 45), (23, 54), (23, 76.5)))  # everything inside it is filled
    outline.weld(3.8, (48.6, 18)).weld(3.2, (43, 52)).weld(2.6, (60, 33), (72, 20), (60, 5.5), (26, 44))
    return outline, outline.bounds[2]


@glyph('@')
def at(w):
    """the a of the small letters; its stem runs on into the round that goes once about it"""
    width, stem, bar = 112, 15.6, 13.6
    a_left, a_right, a_bottom, a_top = 30.5, 83, 9, 63
    left, right = stem / 2, width - stem / 2
    top, bottom, foot = 93.5 - bar / 2, -21.5 + bar / 2, a_bottom + bar / 2
    line = [(86, bottom, 0), (left, bottom, (52, 46)), (left, top, (46, 50)), (right, top, (50, 44)),
            (right, foot, (20, 15)), (a_right - 6, foot, 0)]
    outline = Outline(stroke(line, [bar, stem, bar, stem, bar], arm_end(bar), (0, 0)))
    outline.add(bowl(a_left, a_bottom, a_right, a_top, stem, bar, 3.4, 'left', 6))
    return outline.weld(3, (a_right, a_bottom + bar)), width


@glyph('#')
def numbersign(w):
    """the uprights lean a little, and the bars follow them half of the way"""
    width, stem, bar = 79, 15.6, 14.2
    uprights, levels = (24.5, 54.5), (31, 66)
    lean = 5.5  # how far an upright leaves its middle at the top and at the foot
    outline = Outline()
    for x in uprights:
        left, right = edges(x, stem)
        outline.add([(left - lean, 0, 6.6), (left + lean, CAP_HEIGHT, 6.6),
                     (right + lean, CAP_HEIGHT, 6.6), (right - lean, 0, 6.6)])
    for y in levels:
        outline.add(level_bar(width, y, bar, 6, left=(y - 48.5) * .06))
    for x in uprights:
        for y in levels:
            for edge, height in crossings(edges(x, stem), edges(y, bar)):
                outline.weld(1.8, (edge + lean * (2 * height / CAP_HEIGHT - 1), height))
    return outline, width


PERCENT_ROUND = 42  # the width of a round of % and ‰


def percent_round(left, bottom):
    return ring(left, bottom, left + PERCENT_ROUND, bottom + 51, 14.9, 13)


@glyph('%')
def percent(w):
    width, foot, flat = 111, 31, 16.6  # foot: where the slash starts, flat: its width on a level line
    slant = [(foot, 0, 7), (width - foot - flat, CAP_HEIGHT, 7), (width - foot, CAP_HEIGHT, 7), (foot + flat, 0, 7)]
    return percent_round(0, CAP_HEIGHT - 50).add(percent_round(width - PERCENT_ROUND, -1)).add(slant), width


@glyph('*')
def asterisk(w):
    """five arms, one of them upright; it hangs from the height of the capitals"""
    arm, x, y = 23.5, 22.4, CAP_HEIGHT - 22.5

    def around(degrees, distance):
        angle = math.radians(degrees)
        return x + distance * math.cos(angle), y + distance * math.sin(angle)

    outline = Outline()
    for degrees in (90, 162, 234, 306, 18):
        outline.add(stroke([(x, y, 0), (*around(degrees, arm), 0)], [13], (0, 0), (5.4, 5.4)))
    outline.weld(2, *(around(degrees, 11) for degrees in (54, 126, 198, 270, 342)))
    return outline, 2 * x


@glyph('€')
def euro(w):
    """C with straight walls where the bars cross it, so they meet without a step"""
    width, stem, bar = 70, w.cap_stem, 16
    left = 9  # the back of C; the bars stick out to the left of it
    across, along = .52 * (width - left), 28.5 + OVERSHOOT  # the bends end early, that leaves the walls straight
    outside, inside = (along, across, .8), (across - .95 * stem, along - bar, .8)
    top, bottom = CAP_HEIGHT + OVERSHOOT, -OVERSHOOT
    outer, inner = arm_end(bar)
    outline = Outline([(left, top, outside), (width, top, outer), (width, top - bar, inner),
                       (left + stem, top - bar, inside), (left + stem, bottom + bar, flipped(inside)),
                       (width, bottom + bar, inner), (width, bottom, outer), (left, bottom, flipped(outside))])
    crossbar, levels = 12.4, (CAP_HEIGHT / 2 + 12.7, CAP_HEIGHT / 2 - 12.7)
    for y in levels:
        outline.add(level_bar(51, y, crossbar, 5.6))
    for y in levels:
        outline.weld(1.9, *crossings((left, left + stem), edges(y, crossbar)))
    return outline, width


# ---------- spacing
SIDES = {
    '. , : ; · …': (6.6, 6.6),
    '•': (9, 9),
    "' \"": (7, 7),
    '‘ “ ’ ”': (5.5, 5.5),
    '!': (8.6, 7),
    '?': (4, 5),
    '(': (6.6, 3.6),
    ')': (3.6, 6.6),
    '[': (9, 4),
    ']': (4, 9),
    '{': (4, 5),
    '}': (5, 4),
    '/': (1.8, 1.8),
    '- –': (5.5, 5.5),
    '—': (4, 4),
    '_': (2, 2),
    '+ = × →': (6, 6),
    '&': (6, 6),
    '@': (7.4, 7.8),
    '#': (3.6, 3.6),
    '%': (5.2, 5.2),
    '*': (4, 4),
    '€': (3, 4),
}
KERN = [
    # quotes
    ('‘ “ \' "', 'A', -11),
    ('‘ “ \' "', 'J', -10),
    ('‘ “ \' "', 'a c d e g o q s', -4),
    ('‘ “ \' "', 'T V W Y', 1.5),
    ('L', '‘ “ ’ ” \' "', -13),
    ('A', '‘ “ ’ ” \' "', -8),
    ('T V W Y', '’ ” \' "', 2),
    ('f', '’ ” \' " ? ! ) ] }', 3),
    ('o e s', '’ ” \' "', -1.5),
    ('n m h', '’', -3),
    ('’', 'r', -3),
    ('’', 's t', -2),
    ('. , …', '’ ” \' "', -7),
    ('’ ” \' "', '. , …', -9),
    # points
    ('T P', '. , …', -15.5),
    ('Y V W F', '. , …', -13),
    ('r v w', '. , …', -8.5),
    ('f', '. , …', -6),
    ('. ,', 'T V W Y', -9),
    ('T Y', ': ;', -5),
    ('l', '!', 3),
    # dashes
    ('Y', '- – —', -9),
    ('T', '- – —', -6.5),
    ('V W L K X', '- – —', -4),
    ('r k v w x', '- – —', -2.5),
    ('- – —', 'Y', -9),
    ('- – —', 'T', -6.5),
    ('- – —', 'V W A X', -4),
    ('- – —', 'v w x z', -2),
    # brackets
    ('(', 'j', 11),
    ('[ {', 'j', 7),
    ('( [ {', 'g y', 1),
    ('(', 'A', -1),
    ('T V W Y', ') ] }', 3),
    ('f', '( [ {', 3),
    # slash
    ('/', '/', -8),
    ('/', 'a c d e g o q s A', -4),
    ('/', 'b h k l', 3),
    ('/', '7', 5),
    ('a o b p s', '/', -1),
    ('g y :', '/', 3),
    # & and _
    ('&', 'T V W Y', -8.5),
    ('Q', '&', 2.5),
    ('_', '_', -4),
    ('_', 'j g y', 3),
    ('g y j', '_', 3),
]
