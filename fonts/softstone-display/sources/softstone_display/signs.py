"""Punctuation and signs: quiet helpers, made from the same pieces as the letters. Every dot is the dot of i.

The first part holds what all signs share. figures, code, maths and marks take it from here."""
import math

import pathops

from .measures import ASCENDER, CAP_HEIGHT, DESCENDER, OVERSHOOT, Ends
from .pen import Outline, flipped, glyph
from .pieces import arm_end, bowl, box, dot, ring, stroke

MATHS_MIDDLE = 45.5  # + = × and the arrows: between the middle of the small letters and that of the figures
BRACKET_TOP, BRACKET_BOTTOM = ASCENDER + 1, DESCENDER - 1  # brackets and slashes hold capitals and tails


# ---------- shared parts
def by_small_stem(w, bold):
    """The upright strokes of signs with little white inside. They follow the weight less than a stem does: a heavy one
    would close, a light one would look starved at this size."""
    return bold * w.at(1, regular=.74, black=1.2)


def by_small_bar(w, bold):
    """the same for level strokes"""
    return bold * w.at(1, regular=.76, black=1.15)


def dot_half(w):
    """half of the dot: a touch more than the dot of i in every weight"""
    return w.at(10.1, regular=7.2, black=12.6)


def dot_gap(w):
    """where the stroke over a dot starts; the white between them is the one of i"""
    return 2 * dot_half(w) + w.at(10.5, regular=11.5, black=8.5)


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
def comma_tail(w):
    """how far the tail of a comma hangs below its dot"""
    return w.at(15.5, regular=14, black=17)


def comma_shape(w, x, y, size=1):
    """comma and curly quote: the dot of i, its right side runs on into a short flat tail"""
    half, tail = dot_half(w) * size, comma_tail(w) * size
    size = half / 10.1  # all but the length of the tail grows with the dot
    return [(x, y + .3 * size, (.47 * half, .8 * half)),  # the dot
            (x, y + 2 * half, (half, half)),
            (x + 2 * half, y + 2 * half, (half, half)),
            (x + 2 * half, y + 3 * size, (4 * size, 9 * size)),  # the tail
            (x + 13.2 * size, y - tail, 4.8 * size),
            (x + .8 * size, y - tail, 4.8 * size),
            (x + 7.9 * size, y + .3 * size, (3.6 * size, 5 * size))]


UPPER_DOT = 43  # the foot of the upper dot in : and ;
CENTRED_DOT = 39  # the middle of · and •: a touch over the middle of the small letters


@glyph('.')
def period(w):
    return Outline(dot(0, 0, dot_half(w))), 2 * dot_half(w)


@glyph(':')
def colon(w):
    return Outline(dot(0, 0, dot_half(w)), dot(0, UPPER_DOT, dot_half(w))), 2 * dot_half(w)


@glyph('·')
def periodcentered(w):
    return Outline(dot(0, CENTRED_DOT - dot_half(w), dot_half(w))), 2 * dot_half(w)


@glyph('•')
def bullet(w):
    half = w.at(15.5, regular=13.6, black=18)
    return Outline(dot(0, CENTRED_DOT - half, half)), 2 * half


@glyph('…')
def ellipsis(w):
    step = w.at(33, regular=29, black=39)
    return Outline(*(dot(i * step, 0, dot_half(w)) for i in range(3))), 2 * step + 2 * dot_half(w)


@glyph(',')
def comma(w):
    return Outline(comma_shape(w, 0, 0)), 2 * dot_half(w)


@glyph(';')
def semicolon(w):
    return Outline(comma_shape(w, 0, 0), dot(0, UPPER_DOT, dot_half(w))), 2 * dot_half(w)


# ---------- quotes
QUOTE = .94  # curly quotes are commas, a little smaller


def quote_width(w):
    return 2 * dot_half(w) * QUOTE


def quote_step(w):
    """from one comma of a double quote to the next"""
    return w.at(27.5, regular=22.5, black=33)


def quote_bottom(w):
    """the foot of the dot; its top is level with the ascender"""
    return ASCENDER - quote_width(w)


def quote_tail(w):
    """the end of the tail"""
    return quote_bottom(w) - comma_tail(w) * QUOTE


@glyph('’')
def quoteright(w):
    return Outline(comma_shape(w, 0, quote_bottom(w), QUOTE)), quote_width(w)


@glyph('”')
def quotedblright(w):
    return (Outline(comma_shape(w, 0, quote_bottom(w), QUOTE), comma_shape(w, quote_step(w), quote_bottom(w), QUOTE)),
            quote_step(w) + quote_width(w))


@glyph('‘')
def quoteleft(w):
    outline, width = quoteright(w)
    return outline.turn(width, ASCENDER + quote_tail(w)), width


@glyph('“')
def quotedblleft(w):
    outline, width = quotedblright(w)
    return outline.turn(width, ASCENDER + quote_tail(w)), width


def wedge(middle, bottom, top, foot_width, top_width, corner=7):
    """a stem that gets narrower towards its foot: ! and the straight quotes"""
    return [(middle - foot_width / 2, bottom, corner * .85),
            (middle - top_width / 2, top, corner),
            (middle + top_width / 2, top, corner),
            (middle + foot_width / 2, bottom, corner * .85)]


def straight_quote(w, left=0):
    return wedge(left + w.by_stem(8.75), 70, ASCENDER, w.by_stem(13), w.by_stem(16.8), w.by_stem(7))


@glyph("'")
def quotesingle(w):
    return Outline(straight_quote(w)), w.by_stem(17.5)


@glyph('"')
def quotedbl(w):
    step = quote_step(w) - 1
    return Outline(straight_quote(w), straight_quote(w, step)), step + w.by_stem(17.5)


# ---------- ! and ?
@glyph('!')
def exclam(w):
    upright = wedge(dot_half(w), dot_gap(w), CAP_HEIGHT, w.by_stem(16), w.by_stem(20.2), w.by_stem(8.4))
    return Outline(dot(0, 0, dot_half(w)), upright), 2 * dot_half(w)


@glyph('?')
def question(w):
    """one stroke: an arm, the bend, and back to a short stem over the dot"""
    width, stem, bar = w.by_width(56), w.at(19, regular=12.9, black=22.8), w.at(16.6, regular=11.7, black=18.2)
    foot = w.by_width(25)  # the middle of the short stem and of the dot
    right, top = width - stem / 2, CAP_HEIGHT + OVERSHOOT - bar / 2
    turn, neck = w.at(63, regular=61, black=62.5), w.at(50, regular=48.5, black=50.5)
    line = [(0, top, 0), (right, top, (32, 20)), (right, turn, (13, 15)), (foot, neck, (15, 13)), (foot, dot_gap(w), 0)]
    end = w.by_stem(7.6)
    outline = Outline(stroke(line, [bar, stem, w.at(17.5, regular=11.9, black=19.6), stem], arm_end(bar), (end, end)))
    return outline.add(dot(foot - dot_half(w), 0, dot_half(w))), width


# ---------- brackets: one height, one weight, the right ones are mirrored
BRACKET_MIDDLE = (BRACKET_TOP + BRACKET_BOTTOM) / 2


@glyph_pair('(', ')')
def parenleft(w):
    """straight in the middle, bent at both ends; the ends are cut level"""
    width, stem = w.at(31, regular=27, black=36), w.by_stem(16.8)
    end, back = width - w.by_stem(9.6), stem / 2
    line = [(end, BRACKET_TOP, 0),
            (back, BRACKET_MIDDLE + 32, (30, 30)), (back, BRACKET_MIDDLE - 32, (30, 30)),
            (end, BRACKET_BOTTOM, 0)]
    corner = w.by_stem(7)
    return Outline(stroke(line, [stem, stem, stem], (corner, corner), (corner, corner), level_ends=True)), width


@glyph_pair('[', ']')
def bracketleft(w):
    width, stem, bar = w.at(30, regular=26, black=35), w.by_stem(16.8), w.by_bar(14.4)
    end = w.by_stem(6)
    top, bottom = BRACKET_TOP - bar / 2, BRACKET_BOTTOM + bar / 2
    line = [(width, top, 0), (stem / 2, top, end), (stem / 2, bottom, end), (width, bottom, 0)]
    return Outline(stroke(line, [bar, stem, bar], (end, end), (end, end))), width


@glyph_pair('{', '}')
def braceleft(w):
    """two equal halves: an arm, a bend into the stem, a bend out to the point"""
    width, stem, bar = w.at(44, regular=39, black=50.5), w.by_stem(16.4), w.by_bar(14.4)
    middle, top, end = w.at(22.5, regular=20, black=25.5), BRACKET_TOP - bar / 2, w.by_stem(6)
    point = w.at(13, regular=11, black=18), w.at(15, regular=13, black=19)
    upper = [(width, top, 0), (middle, top, (13, 22)), (middle, BRACKET_MIDDLE, point), (0, BRACKET_MIDDLE, 0)]
    lower = [(x, 2 * BRACKET_MIDDLE - y, corner) for x, y, corner in upper]
    halves = [stroke(line, [bar, stem, bar], (end, end), (end, end)) for line in (upper, lower)]
    left, right = edges(middle, stem)
    return Outline(*halves, box(left, BRACKET_MIDDLE - 24, right, BRACKET_MIDDLE + 24, 0)), width


@glyph('/')
def slash(w):
    lean, flat, end = 33, w.by_stem(17), w.by_stem(7)  # flat: how wide the stroke is on a level line
    return Outline([(0, BRACKET_BOTTOM, end), (lean, BRACKET_TOP, end),
                    (lean + flat, BRACKET_TOP, end), (flat, BRACKET_BOTTOM, end)]), lean + flat


# ---------- lines
@glyph('-')
def hyphen(w):
    width = w.by_width(33)
    return Outline(level_bar(width, 40, w.by_bar(15.8))), width


@glyph('–')
def endash(w):
    width = w.by_width(54)
    return Outline(level_bar(width, 41.5, w.by_bar(15.2))), width


@glyph('—')
def emdash(w):
    width = w.by_width(96)
    return Outline(level_bar(width, 40, w.by_bar(15.2))), width


def underline(w):
    """bottom and top of _, and of the line programs draw under a text"""
    return edges(-19, w.by_bar(14))


@glyph('_')
def underscore(w):
    width, (bottom, top) = w.by_width(60), underline(w)
    return Outline(level_bar(width, (bottom + top) / 2, top - bottom)), width


# ---------- + = × and the arrow
def cross(size, stem, bar, middle, inner_corner=2.6, corner=6.6):
    """two strokes of the same length that cross in the middle"""
    left, right = edges(size / 2, stem)
    bottom, top = edges(middle, bar)
    half = [(left, top, inner_corner), (left, middle + size / 2, corner), (right, middle + size / 2, corner),
            (right, top, inner_corner), (size, top, corner), (size, bottom, corner)]
    return Outline(half + [(size - x, 2 * middle - y, r) for x, y, r in half])


def plus_width(w):
    """+ gives its size to all signs of maths"""
    return w.by_width(62)


def plus_stem(w):
    return w.by_stem(16.8)


def plus_bar(w):
    return w.by_bar(15.4)


def plus_end(w):
    """the corner at the ends"""
    return w.by_bar(6.6)


@glyph('+')
def plus(w):
    size = plus_width(w)
    return cross(size, plus_stem(w), plus_bar(w), MATHS_MIDDLE, w.by_inner_corner(2.6), plus_end(w)), size


def equal_bar(w):
    return w.by_bar(14.8)


def equal_gap(w):
    """from the middle of = to the middle of each bar"""
    return w.at(13.8, regular=12.6, black=15)


@glyph('=')
def equal(w):
    width = w.by_width(60)
    return Outline(*(level_bar(width, MATHS_MIDDLE + y, equal_bar(w)) for y in (equal_gap(w), -equal_gap(w)))), width


@glyph('×')
def multiply(w):
    thickness = w.by_bar(16.4)
    outline = cross(w.by_width(66), thickness, thickness, 0, w.by_inner_corner(2.6), plus_end(w))
    return placed(outline.rotate(45), MATHS_MIDDLE)


def arrow_bar(w):
    """how thick the bar of an arrow is"""
    return w.by_bar(14.8)


def arrow_head(w, tip, middle, bar=14.8, half_height=28.5, upper=15.2, lower=15.2):
    """The head of every arrow, looking right, and the two places where the bar meets it, to be welded.

    bar, upper, lower: how thick the bar and the two arms are in Bold. The tip is blunt, like that of v."""
    bar, upper, lower = w.by_bar(bar), w.by_bar(upper), w.by_bar(lower)
    half_height *= w.at(1, regular=1, black=1.06)  # the thicker the arms, the longer they have to be
    x = tip + 1.6 - w.by_bar(15.2) * .5 ** .5
    line = [(x - half_height, middle + half_height, 0), (x, middle, -2.5), (x - half_height, middle - half_height, 0)]
    places = [(x - upper * .5 ** .5 - bar / 2, middle + bar / 2), (x - lower * .5 ** .5 - bar / 2, middle - bar / 2)]
    end = w.by_bar(6)
    return stroke(line, [upper, lower], (end, end), (end, end)), places


def arrow(w, length=80, bar=14.8, upper=15.2, lower=15.2, half_height=28.5):
    """The one arrow, looking right, its middle at y = 0. The others are this one, turned.

    bar, upper, lower, half_height: as in arrow_head, in Bold."""
    head, places = arrow_head(w, length, 0, bar, half_height, upper, lower)
    return Outline(level_bar(length - 8, 0, w.by_bar(bar)), head).weld(w.by_inner_corner(2.4), *places)


@glyph('→')
def arrowright(w):
    return arrow(w).shift(0, MATHS_MIDDLE), 80


# ---------- the big ones
@glyph('&')
def ampersand(w):
    """The loop form, on one straight slant that runs from the top left to the foot on the right.

    The upper counter is the one of 8, a little smaller, and its right wall is lighter. At the left waist two rounds
    meet in one small notch, as in 8."""
    across, small = w.by_width, w.by_inner_corner
    light = w.at(1, regular=1, black=.92)  # five strokes cross here, so a heavy pen gives some weight back

    def thick(bold):
        return light * w.by_stem(bold)

    def level(bold):
        return light * w.by_bar(bold)

    # The outside is the same in all weights but for its width, the strokes grow to the inside.
    left, right, low_left = across(8.4) + thick(8.7), across(64.8) - thick(8.7), thick(9.3)
    top, bottom = CAP_HEIGHT + OVERSHOOT - level(15.6) / 2, level(15.6) / 2 - OVERSHOOT
    foot = w.at(80, regular=74, black=89)  # both ends on the right
    turn, low_turn = w.at(65, regular=61.5, black=66), w.at(45, regular=47, black=43)  # the middle of the waist
    # A light upper round has no straight sides, like the one of 8.
    upright, lower = w.at(14, regular=16.5, black=14), w.at(11, regular=14, black=11)
    counter = w.at(12.2, regular=15.4, black=12.2), w.at(11, regular=14.2, black=11)
    line = [(foot, 0, 0), (left, turn + 1, (14, 12)),  # up the slant
            (left, top, (upright, 19)), (right, top, (19, upright)), (right, turn, (lower, 13)),  # round the upper one
            (low_left, low_turn, (14, 12)), (low_left, bottom, (22, 22)),  # back and round the lower one
            (across(52), bottom, (22, 18)), (foot, 46, 0)]  # up to the arm
    thickness = [thick(17.8), thick(17.4), level(15.6), thick(17.4), thick(16), thick(18.6), level(15), thick(15.6)]
    end = thick(7.2)
    outline = Outline(stroke(line, thickness, (end, end), (end, end), level_ends=True))
    sill = w.at(60.4, regular=58.5, black=62.5)  # the foot of the upper counter
    # The counter is filled down to the middle of the waist and cut again in the form it has in 8.
    waist_left = low_turn + (turn - low_turn) * (left - low_left) / (right - low_left)  # its height there
    outline.add([(left, waist_left, 0), (left, top, 6), (right, top, 6), (right, turn, 0)])
    outline.cut(oval(across(8.4) + thick(16.4), sill, across(64.8) - thick(15.6), top - level(7.9), counter))

    def waist(*closing):
        """the left contour from the upper round down to the lower one, closed by a few more points"""
        path = pathops.Path()
        pen = path.getPen()
        pen.moveTo((across(8.4), 76.5))
        pen.curveTo((across(8.4), 67.4), (across(10.1), 60.3), (across(13.05), 55))
        pen.curveTo((across(14.05), 53.2), (across(13.8), 51.35), (across(12.2), 50.3))
        pen.curveTo((across(4.4), 45.2), (0, 40.9), (0, 31))
        for point in closing:
            pen.lineTo(point)
        pen.closePath()
        return path

    outline.cut(waist((-6, 31), (-6, 76.5)))  # everything outside the contour goes
    # Everything inside it is filled.
    outline.add(waist((thick(9), 31), (thick(14), 45),
                      (w.at(23, regular=17, black=26), 54), (across(8.4) + thick(14.6), 76.5)))
    outline.weld(small(3.8), (48.6, 18)).weld(small(3.2), (w.at(43, regular=33, black=53), 52))
    outline.weld(small(2.6), (60, 33), (72, 20),
                 (w.at(60, regular=55, black=65), w.at(5.5, regular=9.5, black=3)),
                 (w.at(26, regular=21, black=30), w.at(44, regular=45, black=40)))
    return outline, outline.bounds[2]


@glyph('@')
def at(w):
    """the a of the small letters; its stem runs on into the round that goes once about it"""
    width = w.at(112, regular=107, black=124)
    stem, bar = w.at(15.6, regular=11.5, black=20.2), w.at(13.6, regular=10.3, black=16.6)
    a_left, a_right = w.at(30.5, regular=27, black=34), w.at(83, regular=81, black=92)
    a_bottom, a_top = 9, 63
    left, right = stem / 2, width - stem / 2
    top, bottom, foot = 93.5 - bar / 2, -21.5 + bar / 2, a_bottom + bar / 2
    line = [(w.by_width(86), bottom, 0), (left, bottom, (52, 46)), (left, top, (46, 50)), (right, top, (50, 44)),
            (right, foot, (20, 15)), (a_right - w.at(6, regular=6, black=9), foot, 0)]
    outline = Outline(stroke(line, [bar, stem, bar, stem, bar], arm_end(bar), (0, 0)))
    outline.add(bowl(a_left, a_bottom, a_right, a_top, stem, bar, w.by_inner_corner(3.4), 'left', by_small_stem(w, 6)))
    return outline.weld(w.by_inner_corner(3), (a_right, a_bottom + bar)), width


@glyph('#')
def numbersign(w):
    """the uprights lean a little, and the bars follow them half of the way"""
    width, stem, bar = w.by_width(79), by_small_stem(w, 15.6), by_small_bar(w, 14.2)
    uprights, levels = (w.by_width(24.5), w.by_width(54.5)), (31, 66)
    end = by_small_stem(w, 6.6)
    lean = 5.5  # how far an upright leaves its middle at the top and at the foot
    outline = Outline()
    for x in uprights:
        left, right = edges(x, stem)
        outline.add([(left - lean, 0, end), (left + lean, CAP_HEIGHT, end),
                     (right + lean, CAP_HEIGHT, end), (right - lean, 0, end)])
    for y in levels:
        outline.add(level_bar(width, y, bar, by_small_bar(w, 6), left=(y - 48.5) * .06))
    for x in uprights:
        for y in levels:
            for edge, height in crossings(edges(x, stem), edges(y, bar)):
                outline.weld(w.by_inner_corner(1.8), (edge + lean * (2 * height / CAP_HEIGHT - 1), height))
    return outline, width


def percent_width(w):
    """the width of a round of % and ‰"""
    return w.at(42, regular=39.5, black=48)


def percent_round(w, left, bottom):
    return ring(left, bottom, left + percent_width(w), bottom + 51, by_small_stem(w, 14.9), by_small_bar(w, 13))


@glyph('%')
def percent(w):
    width, foot = w.at(111, regular=104, black=126), w.at(31, regular=29.5, black=35)  # foot: where the slash starts
    flat, end = by_small_stem(w, 16.6), by_small_stem(w, 7)  # flat: the width of the slash on a level line
    slant = [(foot, 0, end), (width - foot - flat, CAP_HEIGHT, end), (width - foot, CAP_HEIGHT, end),
             (foot + flat, 0, end)]
    return percent_round(w, 0, CAP_HEIGHT - 50).add(percent_round(w, width - percent_width(w), -1)).add(slant), width


@glyph('*')
def asterisk(w):
    """five arms, one of them upright; it hangs from the height of the capitals"""
    thickness, end = w.at(13, regular=9.8, black=14.8), by_small_stem(w, 5.4)
    arm, x, y = w.at(23.5, regular=23.5, black=24.5), w.at(22.4, regular=22, black=22.8), CAP_HEIGHT - 22.5

    def around(degrees, distance):
        angle = math.radians(degrees)
        return x + distance * math.cos(angle), y + distance * math.sin(angle)

    outline = Outline()
    for degrees in (90, 162, 234, 306, 18):
        outline.add(stroke([(x, y, 0), (*around(degrees, arm), 0)], [thickness], (0, 0), (end, end)))
    outline.weld(w.by_inner_corner(2), *(around(degrees, .85 * thickness) for degrees in (54, 126, 198, 270, 342)))
    return outline, 2 * x


@glyph('€')
def euro(w):
    """C with straight walls where the bars cross it, so they meet without a step"""
    width, stem, bar = w.by_width(70), w.cap_stem, w.at(16, regular=11.6, black=19)
    left = w.by_width(9)  # the back of C; the bars stick out to the left of it
    across, along = .52 * (width - left), 28.5 + OVERSHOOT  # the bends end early, that leaves the walls straight
    outside, inside = (along, across, .8), (across - .95 * stem, along - bar, .8)
    top, bottom = CAP_HEIGHT + OVERSHOOT, -OVERSHOOT
    outer, inner = arm_end(bar)
    outline = Outline([(left, top, outside), (width, top, outer), (width, top - bar, inner),
                       (left + stem, top - bar, inside), (left + stem, bottom + bar, flipped(inside)),
                       (width, bottom + bar, inner), (width, bottom, outer), (left, bottom, flipped(outside))])
    crossbar, levels = w.by_tight_bar(12.4), (CAP_HEIGHT / 2 + 12.7, CAP_HEIGHT / 2 - 12.7)
    for y in levels:
        outline.add(level_bar(w.by_width(51), y, crossbar, w.by_tight_bar(5.6)))
    for y in levels:
        outline.weld(w.by_inner_corner(1.9), *crossings((left, left + stem), edges(y, crossbar)))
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
    ('[ {', 'j', Ends(7, regular=7, black=9)),
    ('] |', 'j', Ends(0, regular=0, black=3)),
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
    ('Q', '_', Ends(0, regular=0, black=4)),
    ('_', 'j', Ends(3, regular=6, black=11)),
    ('_', 'g y', 3),
    ('g y j', '_', 3),
    # the flag of 1 and the slant of 4 reach far to the left in Black
    ('#', '1 4', Ends(0, regular=0, black=1.8)),
    ('$', '4', Ends(0, regular=0, black=1.5)),
    ('*', '*', Ends(0, regular=0, black=2.5)),
]
