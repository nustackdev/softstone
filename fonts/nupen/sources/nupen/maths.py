"""Maths, money and the small figures.

Maths has the weight of + and =, 15 to 17. Money has that of the figures, with the bars of the euro. The small figures
have that of the rounds of %, 15 and 13."""
import math

from .capitals import B
from .lowercase import c, u
from .measures import CAP_HEIGHT, DESCENDER, OVERSHOOT, X_HEIGHT
from .pen import HANDLE, Outline, flipped, glyph, mirrored
from .pieces import arm_end, box, dot, stroke
from .signs import (
    EQUAL_BAR,
    EQUAL_GAP,
    MATHS_MIDDLE,
    PERCENT_ROUND,
    crossings,
    edges,
    equal,
    glyph_pair,
    level_bar,
    percent,
    percent_round,
    short_strokes,
)

# ---------- maths: the width, the bar and the middle of +
PLUS_WIDTH, PLUS_BAR = 62, 15.4
LOW_BAR = 8.6  # the middle of the bar under ± ≤ ≥
RAISED_MIDDLE = 55.4  # the middle of what stands on that bar


def maths_bar(middle, width=PLUS_WIDTH, thickness=PLUS_BAR):
    return level_bar(width, middle, thickness, 6.6)


@glyph('−')
def minus(w):
    return Outline(maths_bar(MATHS_MIDDLE)), PLUS_WIDTH


@glyph('±')
def plusminus(w):
    left, right = edges(PLUS_WIDTH / 2, 16.8)
    upright = box(left, RAISED_MIDDLE - 28.6, right, RAISED_MIDDLE + 28.6, 6.6)
    outline = Outline(maths_bar(RAISED_MIDDLE), upright, maths_bar(LOW_BAR))
    return outline.weld(1.6, *crossings((left, right), edges(RAISED_MIDDLE, PLUS_BAR))), PLUS_WIDTH


@glyph('÷')
def divide(w):
    half, distance = 9.2, 25.6  # of a dot; from the bar to the middle of a dot
    dots = [dot(PLUS_WIDTH / 2 - half, MATHS_MIDDLE + y - half, half) for y in (distance, -distance)]
    return Outline(maths_bar(MATHS_MIDDLE), *dots), PLUS_WIDTH


@glyph('≠')
def notequal(w):
    outline, width = equal(w)
    stem, half_height, lean = 15.4, 35, 13.5

    def sides(y):
        """both sides of the slanted stroke at this height"""
        return edges(width / 2 + lean * (y - MATHS_MIDDLE) / half_height, stem)

    bottom, top = MATHS_MIDDLE - half_height, MATHS_MIDDLE + half_height
    (low_left, low_right), (top_left, top_right) = sides(bottom), sides(top)
    outline.add([(low_left, bottom, 6.4), (top_left, top, 6.4), (top_right, top, 6.4), (low_right, bottom, 6.4)])
    bar_edges = [y for gap in (EQUAL_GAP, -EQUAL_GAP) for y in edges(MATHS_MIDDLE + gap, EQUAL_BAR)]
    return outline.weld(1.8, *((x, y) for y in bar_edges for x in sides(y))), width


def wave(middle, width):
    """one bend up, one bend down. The thickness is measured upright, so the ends stand straight like those of ="""
    rise, thickness = 6.6, 15.4
    line = [(0, middle + .08 * rise, 6.4), (.29 * width, middle + rise, (12, 15)),
            (.71 * width, middle - rise, (15, 12)), (width, middle - .08 * rise, 6.4)]
    upper = [(x, y + thickness / 2, corner) for x, y, corner in line]
    lower = [(x, y - thickness / 2, flipped(corner)) for x, y, corner in line[::-1]]
    return upper + lower


@glyph('≈')
def approxequal(w):
    width, gap = 63, 13.6
    return Outline(wave(MATHS_MIDDLE + gap, width), wave(MATHS_MIDDLE - gap, width)), width


@glyph_pair('≤', '≥')
def lessequal(w):
    """an open angle with the blunt tip of v, on the bar of ±"""
    width, half_height = 60, 30
    thickness = 16.4  # of an arm, measured upright
    upper = [(0, RAISED_MIDDLE + 5.2, 6), (width, RAISED_MIDDLE + half_height, 6.8),
             (width, RAISED_MIDDLE + half_height - thickness, 6.8)]
    lower = [(x, 2 * RAISED_MIDDLE - y, corner) for x, y, corner in upper[::-1]]
    return Outline([*upper, (21.5, RAISED_MIDDLE, 3.4), *lower], maths_bar(LOW_BAR, width)), width


@glyph('∞')
def infinity(w):
    """two rounds; their inner sides are two straight strokes that cross"""
    width, stem, bar = 108, 17, 15.2
    middle, inner, outer = width / 2, 36, stem / 2  # inner: where the straight strokes begin to turn
    half = 26.5 - bar / 2
    top, bottom = MATHS_MIDDLE + half, MATHS_MIDDLE - half
    left_round = [(middle, MATHS_MIDDLE, 0), (inner, top, (17, 15)), (outer, top, (18, half)),
                  (outer, bottom, (half, 18)), (inner, bottom, (15, 17)), (middle, MATHS_MIDDLE, 0)]
    outline = Outline(stroke(left_round, [15.6, bar, stem, bar, 15.6], (0, 0), (0, 0)))
    outline.add(Outline(outline).mirror(width))
    outline.weld(2.6, (middle - 11, MATHS_MIDDLE), (middle + 11, MATHS_MIDDLE))  # the four corners of the crossing
    return outline.weld(2.6, (middle, MATHS_MIDDLE + 11), (middle, MATHS_MIDDLE - 11)), width


@glyph('√')
def radical(w):
    """v with a short arm to the left and a roof to the right"""
    width, bar, top = 77, 15, CAP_HEIGHT + 1
    return Outline([(0, 50, 6.4), (18.8, 50, 7), (28.5, 23.4, 3.6),  # over the arm, down into the v
                    (39.9, top, 8.6), (width, top, 6.4),  # up and along the roof
                    (width, top - bar, 6.4), (54.1, top - bar, 3.6),  # back under it
                    (37.7, 0, 6.4), (21.9, 0, 6.4),  # the foot
                    (7.6, 50 - bar, 4), (0, 50 - bar, 6.4)]), width


@glyph('∑')
def summation(w):
    """the bars of E, the slants of Z"""
    width, bar, middle = 66, 16, CAP_HEIGHT / 2
    point, flat = 42, 21.6  # where the slants meet, and their width on a level line
    upper = [(0, CAP_HEIGHT, 7.4), (width, CAP_HEIGHT, 6.8), (width, CAP_HEIGHT - bar, 6.8),
             (23.5, CAP_HEIGHT - bar, 3.8)]
    lower = [(x, CAP_HEIGHT - y, corner) for x, y, corner in upper[::-1]]
    left = [(0, bar + 1.5, 8), (point - flat, middle, 3.4), (0, CAP_HEIGHT - bar - 1.5, 8)]
    return Outline([*upper, (point, middle, 7), *lower, *left]), width


@glyph('¬')
def logicalnot(w):
    top, right = MATHS_MIDDLE + 6, PLUS_WIDTH - 16.8 / 2
    line = [(0, top, 0), (right, top, 6), (right, top - 33, 0)]
    return Outline(stroke(line, [PLUS_BAR, 16.8], (6.6, 6.6), (6.6, 6.6))), PLUS_WIDTH


@glyph('‰')
def perthousand(w):
    outline, width = percent(w)
    left = width + 7.4
    return outline.add(percent_round(left, -1)), left + PERCENT_ROUND


# ---------- greek
@glyph('µ', '\u03bc')  # the sign for micro and the Greek letter
def mu(w):
    """u, but its left stem goes down and meets a level foot, as in p.

    The bend inside is a little tighter than in u, so the joint stays light."""
    _, width = u(w)
    stem, bar, end = w.stem, w.bar, w.corner
    return Outline([(0, DESCENDER, end), (0, X_HEIGHT, end), (stem, X_HEIGHT, end),  # the left stem
                    (stem, bar, (18, 16)), (width - stem, bar, w.inner_corner),  # the bend inside
                    (width - stem, X_HEIGHT, end), (width, X_HEIGHT, end), (width, 0, end),  # the right stem
                    (stem, 0, 0), (stem, DESCENDER, end)]), width


@glyph('π')
def pi(w):
    """two stems of n under one roof; the right one ends in the foot of l, so it never reads as a table"""
    width, stem, bar = 82, w.stem, w.bar
    left, right = 9.2, width - 9.2  # the outer sides of the stems
    roof, overhang, knot = 6.8, .8 * w.inner_corner, w.inner_corner
    outer, inner = arm_end(bar)
    foot = [(right, .95 * bar, (7, 8)), (width + 2, .95 * bar, inner), (width + 2, 0, outer),
            (right - stem, 0, (24, 17))]
    return Outline([(0, X_HEIGHT, roof), (width, X_HEIGHT, roof), (width, X_HEIGHT - bar, roof),
                    (right, X_HEIGHT - bar, overhang), *foot, (right - stem, X_HEIGHT - bar, knot),
                    (left + stem, X_HEIGHT - bar, knot), (left + stem, 0, w.corner), (left, 0, w.corner),
                    (left, X_HEIGHT - bar, overhang), (0, X_HEIGHT - bar, roof)]), width + 2


# ---------- money: as high and heavy as the figures and the euro
@glyph('£')
def sterling(w):
    """the hook of f, the foot of L, one bar of the euro"""
    width, stem, bar = 66, .98 * w.cap_stem, .97 * w.cap_bar
    left = 13
    middle, top = left + stem / 2, CAP_HEIGHT + OVERSHOOT - bar / 2
    outer, inner = arm_end(bar)
    hook = stroke([(width - 3, top, 0), (middle, top, (29, 27)), (middle, 5, 0)], [bar, stem], (inner, outer), (0, 0))
    crossbar, crossbar_middle = 13.2, 46
    outline = Outline(hook, maths_bar(bar / 2, width, bar), level_bar(50, crossbar_middle, crossbar, 5.8))
    outline.weld(2, *crossings((left, left + stem), edges(crossbar_middle, crossbar)))
    return outline.weld(3.4, (left + stem, bar), (left, bar)), width


@glyph('¥')
def yen(w):
    """Y with a higher fork, so two bars find room on its stem"""
    width, bar = 76, 11.8
    middle, stem = width / 2, .96 * w.cap_stem
    left, right = edges(middle, stem)
    half = [(left, 0, w.cap_corner), (left, 46, 4), (0, CAP_HEIGHT, 8.6), (20.6, CAP_HEIGHT, 8.6),
            (middle - 1.2, 63.5, 3.9)]
    levels = (39.6, 16.8)
    outline = Outline([*half, *mirrored(half, width)])
    outline.add(*(level_bar(width - 16, y, bar, 5.4, left=8) for y in levels))
    for y in levels:
        outline.weld(1.8, *crossings((left, right), edges(y, bar)))
    return outline, width


@glyph('¢')
def cent(w):
    """c in the middle of the figures, with the short strokes of the dollar"""
    outline, width = c(w)
    middle, thickness = .56 * width, 15.6
    bottom = (CAP_HEIGHT - X_HEIGHT) / 2
    top = bottom + X_HEIGHT
    outline.shift(0, bottom).add(*short_strokes(middle, thickness, bottom, top, 12.5, 6.2))
    return outline.weld(2, *crossings(edges(middle, thickness), (top + 1, bottom - 1))), width


@glyph('₿')
def bitcoin(w):
    outline, width = B(w)
    first, second, thickness = 18.2, 42.4, 12.2
    outline.add(box(first, CAP_HEIGHT - 8, second, CAP_HEIGHT, 0), box(first, 0, second, 8, 0))  # level between them
    for x in (first, second):
        outline.add(*short_strokes(x, thickness, 0, CAP_HEIGHT, 12, 5.8))
    # Right of the second stroke the bowl already turns, so the corner lies a little deeper.
    outline.weld(1.8, *crossings((*edges(first, thickness), second - thickness / 2), (CAP_HEIGHT, 0)),
                 *crossings([second + thickness / 2], (CAP_HEIGHT - 1.6, 1.6)))
    return outline, width


@glyph('₹')
def rupee(w):
    """two bars on a short straight stem, as in the euro; under them it turns into the bowl of R, and a leg"""
    width, stem, right = 65, 17.6, 49  # right: the outer side of the stem
    top_bar, bar, arm = 13.2, 12.2, 40  # arm: the middle of the stroke that comes back to the left
    level = CAP_HEIGHT - top_bar - 10.8 - bar / 2  # of the second bar; 10.8 is the white between the two
    middle = right - stem / 2
    bowl = stroke([(middle, CAP_HEIGHT - 4, 0), (middle, arm, (26, 27)), (0, arm, 0)], [stem, 13.6], (0, 0), (6.4, 6.4))
    leg = [(4, arm - 2, 0), (27.5, arm - 2, 0), (60, 0, 7.4), (36, 0, 7.4)]
    outline = Outline(maths_bar(CAP_HEIGHT - top_bar / 2, width, top_bar), maths_bar(level, width, bar), bowl, leg)
    outline.weld(1.8, *crossings((right - stem, right), (CAP_HEIGHT - top_bar, *edges(level, bar))))
    return outline.weld(2.2, (30, 36), (8, 34.5)), width


# ---------- small figures: the forms of the big ones, drawn again for their size
SMALL_HEIGHT, SMALL_STEM = 56, 14.9
SMALL_TOP, SMALL_BOTTOM = SMALL_HEIGHT + .8, -.8  # of the round ones


def small_one():
    left, slope, cut = 14.6, .62, 3.6
    right = left + SMALL_STEM

    def upper(x):
        return SMALL_HEIGHT - (left + 2 - x) * slope

    def lower(x):
        return upper(x) - 12.6 * math.hypot(1, slope)

    return Outline([(left, 0, 6.6), (left, lower(left), 2.6),
                    (cut, lower(cut), 5), (0, upper(0), 4.6),  # the end of the flag
                    (left + 2, SMALL_HEIGHT, 6), (right, SMALL_HEIGHT, 6.6), (right, 0, 6.6)]), right


def small_two():
    width, stem, bar = 41, SMALL_STEM, 12.6
    arm, right = 1.5, 39.5
    flat, turn = 17.8, 35  # as in 2: the width of the slant, and the height at which the bowl becomes the slant
    slope = (turn - bar) / (right - flat - .6)
    inner_turn = bar + slope * (right - stem)
    outer, _ = arm_end(bar)
    return Outline([(arm, SMALL_TOP, outer), (right, SMALL_TOP, (.58 * right, 14)), (right, turn, (10, 13)),
                    (flat + .6, bar, 3), (width, bar, 5.4), (width, 0, 5.4), (0, 0, 7), (0, bar, 7),
                    (right - stem, inner_turn, (7, 4.5)), (right - stem, SMALL_TOP - bar, (4, 9)),
                    (arm, SMALL_TOP - bar, 4)]), width


def small_three():
    width, stem, bar = 41, SMALL_STEM, 11.8
    upper_right, waist = 38.6, .53 * SMALL_HEIGHT
    lap, half_bar = .4 * bar, .49 * bar
    bar_left = 12
    outer, inner = arm_end(bar)
    outline = Outline()
    for right, arm, arm_out, waist_out, arm_in, waist_in in (  # as in 3
            (upper_right, 1.5, SMALL_TOP, waist - lap, SMALL_TOP - bar, waist + half_bar),
            (width, 0, SMALL_BOTTOM, waist + lap, SMALL_BOTTOM + bar, waist - half_bar)):
        outside, inside = abs(arm_out - waist_out) / 2, abs(arm_in - waist_in) / 2
        outline.add([(arm, arm_out, outer), (right, arm_out, (.58 * right, outside)),
                     (right, waist_out, (outside, .5 * right, .69)), (bar_left + 5, waist_out, 0),
                     (bar_left + 5, waist_in, 0), (right - stem, waist_in, (.2 * right, inside)),
                     (right - stem, arm_in, (inside, .26 * right)), (arm, arm_in, inner)])
    outline.add(box(bar_left, waist - half_bar, bar_left + 14, waist + half_bar, [4.6, 0, 0, 4.6]))
    return outline.weld(2.4, (upper_right - 3, waist)), width


def small_four():
    width, right, left = 49, 41, 27  # right, left: the stem
    bottom, top = 8.6, 20  # the bar
    peak = 31.5
    slope = (SMALL_HEIGHT - top - 1) / peak
    flat = 12 * math.hypot(1, 1 / slope)
    outline = Outline([(0, bottom, 6.6), (0, top + 1, 6.6), (peak, SMALL_HEIGHT, 5.6), (right, SMALL_HEIGHT, 6.4),
                       (right, top, 2.4), (width, top, 5), (width, bottom, 5), (right, bottom, 2.4),
                       (right, 0, 6.4), (left, 0, 6.4), (left, bottom, 2.4)])
    counter = [(flat - 1 / slope, top, 2), (left, top + 1 + slope * (left - flat), 1), (left, top, 2.4)]
    return outline.cut(counter, handle=HANDLE), width


def superior(figure):
    """a small figure up where the capitals end; it reaches a little over them"""
    outline, width = figure
    return outline.shift(0, CAP_HEIGHT + 5 - SMALL_HEIGHT), width


@glyph('¹')
def onesuperior(w):
    return superior(small_one())


@glyph('²')
def twosuperior(w):
    return superior(small_two())


@glyph('³')
def threesuperior(w):
    return superior(small_three())


def fraction(upper, lower, slash, lower_left):
    """slash: where the slash stands on the baseline. lower_left: where the lower figure starts"""
    outline, _ = upper
    lower_outline, lower_width = lower
    lean, thickness = 38, 15.4
    outline.shift(0, CAP_HEIGHT - SMALL_HEIGHT)
    outline.add([(slash, 0, 6.6), (slash + lean, CAP_HEIGHT, 6.6),
                 (slash + lean + thickness, CAP_HEIGHT, 6.6), (slash + thickness, 0, 6.6)])
    return outline.add(lower_outline.shift(lower_left)), lower_left + lower_width


@glyph('½')
def onehalf(w):
    return fraction(small_one(), small_two(), 19.5, 68)


@glyph('¼')
def onequarter(w):
    return fraction(small_one(), small_four(), 19.5, 56)


@glyph('¾')
def threequarters(w):
    return fraction(small_three(), small_four(), 28.5, 65)


# ---------- spacing
SIDES = {
    '− ± ÷ ≠ ≈ ≤ ≥ ¬ ∞': (6, 6),
    '√': (3.6, 3.4),
    '∑': (6, 4),
    '‰': (5.2, 5.2),
    'µ \u03bc': (8.9, 8.9),
    'π': (3.4, 2.6),
    '£ ₹': (4, 4),
    '¥': (2.6, 2.6),
    '¢': (6.6, 5),
    '₿': (9.4, 6.2),
    '¹': (3, 5),
    '² ³': (4, 4),
    '½ ¼': (5.4, 5),
    '¾': (6.4, 4),
}
KERN = [
    ('A L', '¹ ² ³', -8),
    ('f T V W Y', '¹ ² ³', 3),
    ('r v w y k x', '¹ ² ³', 1),
    ('¹ ² ³', '. ,', -6),
    ('1', '½ ¼', 1),
    ('¥', '4', -2.5),
    ('₹', '4', -.8),
    ('¥ £ ₹ ₿', '1', -1),
    ('√', '4 A', -5),
]
