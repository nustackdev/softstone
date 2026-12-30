"""Maths, money and the small figures.

In Bold, maths has the weight of + and =, 15 to 17. Money has that of the figures, with the bars of the euro. The small
figures have that of the rounds of %, 15 and 13, and follow the weight as these do."""
import math

from .capitals import B
from .lowercase import c, u
from .measures import CAP_HEIGHT, DESCENDER, OVERSHOOT, X_HEIGHT
from .pen import HANDLE, Outline, flipped, glyph, mirrored
from .pieces import arm_end, box, dot, stroke
from .signs import (
    MATHS_MIDDLE,
    by_small_bar,
    by_small_stem,
    crossings,
    edges,
    equal,
    equal_bar,
    equal_gap,
    glyph_pair,
    level_bar,
    percent,
    percent_round,
    percent_width,
    plus_bar,
    plus_end,
    plus_stem,
    plus_width,
    short_strokes,
)


# ---------- maths: the width, the strokes and the middle of +
def low_bar(w):
    """the middle of the bar under ± ≤ ≥"""
    return w.at(8.6, regular=8.1, black=7.4)


def raised_middle(w):
    """the middle of what stands on that bar"""
    return w.at(55.4, regular=54, black=57)


def maths_bar(w, middle, width=None):
    return level_bar(width or plus_width(w), middle, plus_bar(w), plus_end(w))


@glyph('−')
def minus(w):
    return Outline(maths_bar(w, MATHS_MIDDLE)), plus_width(w)


@glyph('±')
def plusminus(w):
    width, middle, half = plus_width(w), raised_middle(w), w.at(28.6, regular=27, black=30.4)
    left, right = edges(width / 2, plus_stem(w))
    upright = box(left, middle - half, right, middle + half, plus_end(w))
    outline = Outline(maths_bar(w, middle), upright, maths_bar(w, low_bar(w)))
    return outline.weld(w.by_inner_corner(1.6), *crossings((left, right), edges(middle, plus_bar(w)))), width


@glyph('÷')
def divide(w):
    width, half = plus_width(w), w.by_stem(9.2)  # of a dot
    distance = half + plus_bar(w) / 2 + w.at(8.7, regular=9.5, black=7.6)  # from the bar to the middle of a dot
    dots = [dot(width / 2 - half, MATHS_MIDDLE + y - half, half) for y in (distance, -distance)]
    return Outline(maths_bar(w, MATHS_MIDDLE), *dots), width


@glyph('≠')
def notequal(w):
    outline, width = equal(w)
    stem, half_height, lean = plus_bar(w), w.at(35, regular=33, black=38), 13.5

    def sides(y):
        """both sides of the slanted stroke at this height"""
        return edges(width / 2 + lean * (y - MATHS_MIDDLE) / half_height, stem)

    bottom, top = MATHS_MIDDLE - half_height, MATHS_MIDDLE + half_height
    (low_left, low_right), (top_left, top_right) = sides(bottom), sides(top)
    end = w.by_bar(6.4)
    outline.add([(low_left, bottom, end), (top_left, top, end), (top_right, top, end), (low_right, bottom, end)])
    bar_edges = [y for gap in (equal_gap(w), -equal_gap(w)) for y in edges(MATHS_MIDDLE + gap, equal_bar(w))]
    return outline.weld(w.by_inner_corner(1.8), *((x, y) for y in bar_edges for x in sides(y))), width


def wave(w, middle, width):
    """one bend up, one bend down. The thickness is measured upright, so the ends stand straight like those of ="""
    rise, thickness, end = 6.6, plus_bar(w), w.by_bar(6.4)
    line = [(0, middle + .08 * rise, end), (.29 * width, middle + rise, (12, 15)),
            (.71 * width, middle - rise, (15, 12)), (width, middle - .08 * rise, end)]
    upper = [(x, y + thickness / 2, corner) for x, y, corner in line]
    lower = [(x, y - thickness / 2, flipped(corner)) for x, y, corner in line[::-1]]
    return upper + lower


@glyph('≈')
def approxequal(w):
    width, gap = w.by_width(63), w.at(13.6, regular=12.4, black=15)
    return Outline(wave(w, MATHS_MIDDLE + gap, width), wave(w, MATHS_MIDDLE - gap, width)), width


@glyph_pair('≤', '≥')
def lessequal(w):
    """an open angle with the blunt tip of v, on the bar of ±"""
    width, middle, half_height = w.by_width(60), raised_middle(w), w.at(30, regular=29, black=31)
    thickness = w.by_bar(16.4)  # of an arm, measured upright
    end, notch = w.by_bar(6.8), w.at(21.5, regular=15.5, black=28.5)
    upper = [(0, middle + w.by_bar(5.2), w.by_bar(6)), (width, middle + half_height, end),
             (width, middle + half_height - thickness, end)]
    lower = [(x, 2 * middle - y, corner) for x, y, corner in upper[::-1]]
    return Outline([*upper, (notch, middle, w.by_inner_corner(3.4)), *lower], maths_bar(w, low_bar(w), width)), width


@glyph('∞')
def infinity(w):
    """two rounds; their inner sides are two straight strokes that cross"""
    width, stem, bar = w.at(108, regular=102, black=119), by_small_stem(w, 17), w.at(15.2, regular=10.9, black=17.5)
    slant = w.at(15.6, regular=11, black=18)  # of the strokes that cross
    middle, outer = width / 2, stem / 2
    inner = w.at(36, regular=34, black=40)  # where the straight strokes begin to turn
    half = w.at(26.5, regular=25.5, black=28.5) - bar / 2
    top, bottom = MATHS_MIDDLE + half, MATHS_MIDDLE - half
    left_round = [(middle, MATHS_MIDDLE, 0), (inner, top, (17, 15)), (outer, top, (18, half)),
                  (outer, bottom, (half, 18)), (inner, bottom, (15, 17)), (middle, MATHS_MIDDLE, 0)]
    outline = Outline(stroke(left_round, [slant, bar, stem, bar, slant], (0, 0), (0, 0)))
    outline.add(Outline(outline).mirror(width))
    joint = w.at(2.6, regular=2.8, black=3.3)
    corner = .705 * slant  # so far from the middle are the four corners of the crossing
    outline.weld(joint, (middle - corner, MATHS_MIDDLE), (middle + corner, MATHS_MIDDLE))
    outline.weld(joint, (middle, MATHS_MIDDLE + corner), (middle, MATHS_MIDDLE - corner))
    return outline, width


@glyph('√')
def radical(w):
    """v with a short arm to the left and a roof to the right"""
    width, bar, top, end = w.at(77, regular=74, black=86), w.by_bar(15), CAP_HEIGHT + 1, w.by_stem(6.4)
    notch = w.at(28.5, regular=29.6, black=31.5), w.at(23.4, regular=18.5, black=27.5)
    joint = w.by_inner_corner(3.6)
    return Outline([(0, 50, end), (w.at(18.8, regular=16.8, black=22), 50, w.by_stem(7)), (*notch, joint),  # into the v
                    (w.at(39.9, regular=44, black=43), top, w.by_stem(8.6)), (width, top, end),  # up, along the roof
                    (width, top - bar, end), (w.at(54.1, regular=53, black=61.4), top - bar, joint),  # back under it
                    (w.at(37.7, regular=37, black=46), 0, end),  # the foot
                    (w.at(21.9, regular=26, black=23.5), 0, end),
                    (w.at(7.6, regular=10, black=10.5), 50 - bar, w.by_inner_corner(4)), (0, 50 - bar, end)]), width


@glyph('∑')
def summation(w):
    """the bars of E, the slants of Z"""
    width, bar, middle = w.by_width(66), w.by_bar(16), CAP_HEIGHT / 2
    flat = w.by_stem(21.6)  # the width of the slants on a level line
    point = 20.4 + flat  # where they meet
    end = w.by_bar(6.8)
    upper = [(0, CAP_HEIGHT, w.by_bar(7.4)), (width, CAP_HEIGHT, end), (width, CAP_HEIGHT - bar, end),
             (w.by_stem(23.5), CAP_HEIGHT - bar, w.by_inner_corner(3.8))]
    lower = [(x, CAP_HEIGHT - y, corner) for x, y, corner in upper[::-1]]
    left = [(0, bar + 1.5, w.by_stem(8)), (point - flat, middle, w.by_inner_corner(3.4)),
            (0, CAP_HEIGHT - bar - 1.5, w.by_stem(8))]
    return Outline([*upper, (point, middle, w.by_stem(7)), *lower, *left]), width


@glyph('¬')
def logicalnot(w):
    width, stem, end = plus_width(w), plus_stem(w), plus_end(w)
    top, right = MATHS_MIDDLE + 6, width - stem / 2
    line = [(0, top, 0), (right, top, 6), (right, top - 33, 0)]
    return Outline(stroke(line, [plus_bar(w), stem], (end, end), (end, end))), width


@glyph('‰')
def perthousand(w):
    outline, width = percent(w)
    left = width + 7.4
    return outline.add(percent_round(w, left, -1)), left + percent_width(w)


# ---------- greek
@glyph('µ', '\u03bc')  # the sign for micro and the Greek letter
def mu(w):
    """u, but its left stem goes down and meets a level foot, as in p.

    The bend inside is a little tighter than in u, so the joint stays light."""
    _, width = u(w)
    inside = w.at(18, regular=23, black=14), w.at(16, regular=20, black=13)
    stem, bar, end = w.stem, w.bar, w.corner
    return Outline([(0, DESCENDER, end), (0, X_HEIGHT, end), (stem, X_HEIGHT, end),  # the left stem
                    (stem, bar, inside), (width - stem, bar, w.inner_corner),  # the bend inside
                    (width - stem, X_HEIGHT, end), (width, X_HEIGHT, end), (width, 0, end),  # the right stem
                    (stem, 0, 0), (stem, DESCENDER, end)]), width


@glyph('π')
def pi(w):
    """two stems of n under one roof; the right one ends in the foot of l, so it never reads as a table"""
    width, stem, bar = w.by_width(82), w.stem, w.bar
    left, right = w.by_width(9.2), width - w.by_width(9.2)  # the outer sides of the stems
    roof, overhang, knot = w.by_bar(6.8), .8 * w.inner_corner, w.inner_corner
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
    width, stem, bar = w.by_width(66), .98 * w.cap_stem, .97 * w.cap_bar
    left = w.by_width(13)
    middle, top = left + stem / 2, CAP_HEIGHT + OVERSHOOT - bar / 2
    outer, inner = arm_end(bar)
    hook = stroke([(width - 3, top, 0), (middle, top, (29, 27)), (middle, 5, 0)], [bar, stem], (inner, outer), (0, 0))
    crossbar, crossbar_middle = w.by_tight_bar(13.2), 46
    outline = Outline(hook, level_bar(width, bar / 2, bar, plus_end(w)),
                      level_bar(w.by_width(50), crossbar_middle, crossbar, w.by_tight_bar(5.8)))
    outline.weld(w.by_inner_corner(2), *crossings((left, left + stem), edges(crossbar_middle, crossbar)))
    return outline.weld(w.by_inner_corner(3.4), (left + stem, bar), (left, bar)), width


@glyph('¥')
def yen(w):
    """Y with a higher fork, so two bars find room on its stem"""
    width, bar = w.at(76, regular=72, black=84), w.at(11.8, regular=8.6, black=12.2)
    levels = w.at(39.6, regular=38, black=42.4), w.at(16.8, regular=16.8, black=18.2)
    middle, stem = width / 2, .96 * w.cap_stem
    left, right = edges(middle, stem)
    end, joint = w.by_stem(8.6), w.by_inner_corner(1.8)
    foot = min(w.cap_corner, levels[1] - bar / 2 - joint)  # it ends under the lower bar
    half = [(left, 0, foot), (left, w.at(46, regular=43, black=47.5), w.by_inner_corner(4)),
            (0, CAP_HEIGHT, end), (w.by_stem(20.6), CAP_HEIGHT, end),
            (middle - 1.2, w.at(63.5, regular=57, black=70), w.by_inner_corner(3.9))]
    outline = Outline([*half, *mirrored(half, width)])
    outline.add(*(level_bar(width - 16, y, bar, w.by_tight_bar(5.4), left=8) for y in levels))
    for y in levels:
        outline.weld(joint, *crossings((left, right), edges(y, bar)))
    return outline, width


@glyph('¢')
def cent(w):
    """c in the middle of the figures, with the short strokes of the dollar"""
    outline, width = c(w)
    middle, thickness = .56 * width, by_small_stem(w, 15.6)
    bottom = (CAP_HEIGHT - X_HEIGHT) / 2
    top = bottom + X_HEIGHT
    outline.shift(0, bottom).add(*short_strokes(middle, thickness, bottom, top, 12.5, by_small_stem(w, 6.2)))
    return outline.weld(w.by_inner_corner(2), *crossings(edges(middle, thickness), (top + 1, bottom - 1))), width


@glyph('₿')
def bitcoin(w):
    outline, width = B(w)
    first, second, thickness = w.by_width(18.2), w.by_width(42.4), by_small_stem(w, 12.2)
    outline.add(box(first, CAP_HEIGHT - 8, second, CAP_HEIGHT, 0), box(first, 0, second, 8, 0))  # level between them
    for x in (first, second):
        outline.add(*short_strokes(x, thickness, 0, CAP_HEIGHT, 12, by_small_stem(w, 5.8)))
    # Right of the second stroke the bowl already turns, so the corner lies a little deeper.
    outline.weld(w.by_inner_corner(1.8),
                 *crossings((*edges(first, thickness), second - thickness / 2), (CAP_HEIGHT, 0)),
                 *crossings([second + thickness / 2], (CAP_HEIGHT - 1.6, 1.6)))
    return outline, width


@glyph('₹')
def rupee(w):
    """two bars on a short straight stem, as in the euro; under them it turns into the bowl of R, and a leg"""
    width, stem, right = w.by_width(65), w.by_stem(17.6), w.by_width(49)  # right: the outer side of the stem
    top_bar, bar = w.by_tight_bar(13.2), w.by_tight_bar(12.2)
    arm, arm_bar = 40, w.by_bar(13.6)  # arm: the middle of the stroke that comes back to the left
    white = w.at(10.8, regular=13, black=9.5)  # between the two bars
    level = CAP_HEIGHT - top_bar - white - bar / 2  # of the second bar
    middle, end = right - stem / 2, w.by_stem(7.4)
    bowl = stroke([(middle, CAP_HEIGHT - 4, 0), (middle, arm, (26, 27)), (0, arm, 0)], [stem, arm_bar], (0, 0),
                  (w.by_bar(6.4), w.by_bar(6.4)))
    leg_right, flat, start = w.by_width(60), w.at(24, regular=16.2, black=29.5), w.at(4, regular=6, black=4)
    leg = [(start, arm - 2, 0), (start + flat - .5, arm - 2, 0), (leg_right, 0, end), (leg_right - flat, 0, end)]
    outline = Outline(level_bar(width, CAP_HEIGHT - top_bar / 2, top_bar, plus_end(w)),
                      level_bar(width, level, bar, plus_end(w)), bowl, leg)
    outline.weld(w.by_inner_corner(1.8), *crossings((right - stem, right), (CAP_HEIGHT - top_bar, *edges(level, bar))))
    under = arm - arm_bar / 2  # the foot of the arm, where the leg leaves it
    left_leg = start + (leg_right - flat - start) * (arm - 2 - under) / (arm - 2)
    outline.weld(w.by_inner_corner(2.2), (start + flat + 2, under + 2.8))
    return outline.weld(w.at(2.2, regular=3.6, black=2.6), (left_leg, under)), width


# ---------- small figures: the forms of the big ones, drawn again for their size
SMALL_HEIGHT = 56
SMALL_TOP, SMALL_BOTTOM = SMALL_HEIGHT + .8, -.8  # of the round ones


def small_stem(w):
    return by_small_stem(w, 14.9)


def small_one(w):
    left, slope, cut = 14.6, .62, 3.6
    right = left + small_stem(w)
    end, thickness = by_small_stem(w, 6.6), by_small_stem(w, 12.6)

    def upper(x):
        return SMALL_HEIGHT - (left + 2 - x) * slope

    def lower(x):
        return upper(x) - thickness * math.hypot(1, slope)

    return Outline([(left, 0, end), (left, lower(left), 2.6),
                    (cut, lower(cut), 5), (0, upper(0), 4.6),  # the end of the flag
                    (left + 2, SMALL_HEIGHT, 6), (right, SMALL_HEIGHT, end), (right, 0, end)]), right


def small_two(w):
    width, stem, bar = w.by_width(41), small_stem(w), by_small_bar(w, 12.6)
    arm, right = 1.5, w.by_width(39.5)
    # As in 2: the width of the slant, and the height at which the bowl becomes the slant.
    flat, turn = by_small_stem(w, 17.8), 35
    slope = (turn - bar) / (right - flat - .6)
    inner_turn = bar + slope * (right - stem)
    outer, _ = arm_end(bar)
    foot, end = by_small_stem(w, 7), by_small_bar(w, 5.4)
    # The inside bends hold what the stroke leaves of the outside ones.
    inner_lower = w.at(7, regular=10, black=5), w.at(4.5, regular=8, black=3.5)
    inner_upper = w.at(4, regular=8, black=3), w.at(9, regular=13, black=7.5)
    return Outline([(arm, SMALL_TOP, outer), (right, SMALL_TOP, (.58 * right, 14)), (right, turn, (10, 13)),
                    (flat + .6, bar, 3), (width, bar, end), (width, 0, end), (0, 0, foot), (0, bar, foot),
                    (right - stem, inner_turn, inner_lower), (right - stem, SMALL_TOP - bar, inner_upper),
                    (arm, SMALL_TOP - bar, by_small_bar(w, 4))]), width


def small_three(w):
    width, stem, bar = w.by_width(41), small_stem(w), by_small_bar(w, 11.8)
    upper_right, waist = w.by_width(38.6), .53 * SMALL_HEIGHT
    lap, half_bar = .4 * bar, .49 * bar
    bar_left, end = w.by_width(12), by_small_bar(w, 4.6)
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
    outline.add(box(bar_left, waist - half_bar, bar_left + 14, waist + half_bar, [end, 0, 0, end]))
    return outline.weld(w.at(2.4, regular=2.2, black=3.1), (upper_right - 3, waist)), width


def small_four(w):
    width, right = w.at(49, regular=46, black=57.5), w.at(41, regular=38.5, black=48.5)
    left = right - w.at(14, regular=10.4, black=15.8)  # right, left: the stem
    bottom = w.at(8.6, regular=9.5, black=7.6)
    top = bottom + w.at(11.4, regular=8.7, black=12)  # the bar
    peak = w.at(31.5, regular=31, black=36)
    corner, end, joint = by_small_stem(w, 6.6), by_small_stem(w, 6.4), w.by_inner_corner(2.4)
    bar_end = by_small_bar(w, 5)
    slope = (SMALL_HEIGHT - top - 1) / peak
    flat = w.at(12, regular=8.9, black=12.8) * math.hypot(1, 1 / slope)
    outline = Outline([(0, bottom, corner), (0, top + 1, corner), (peak, SMALL_HEIGHT, by_small_stem(w, 5.6)),
                       (right, SMALL_HEIGHT, end), (right, top, joint), (width, top, bar_end), (width, bottom, bar_end),
                       (right, bottom, joint), (right, 0, end), (left, 0, end), (left, bottom, joint)])
    counter = [(flat - 1 / slope, top, 2), (left, top + 1 + slope * (left - flat), 1), (left, top, joint)]
    return outline.cut(counter, handle=HANDLE), width


def superior(figure):
    """a small figure up where the capitals end; it reaches a little over them"""
    outline, width = figure
    return outline.shift(0, CAP_HEIGHT + 5 - SMALL_HEIGHT), width


@glyph('¹')
def onesuperior(w):
    return superior(small_one(w))


@glyph('²')
def twosuperior(w):
    return superior(small_two(w))


@glyph('³')
def threesuperior(w):
    return superior(small_three(w))


def fraction(w, upper, lower, lap, step):
    """lap: how far the foot of the slash reaches under the upper figure. step: from this foot to the lower figure"""
    outline, upper_width = upper
    lower_outline, lower_width = lower
    lean, thickness, end = 38, by_small_stem(w, 15.4), by_small_stem(w, 6.6)
    slash = upper_width - lap * w.at(1, regular=1, black=.85)
    lower_left = slash + thickness + step
    outline.shift(0, CAP_HEIGHT - SMALL_HEIGHT)
    outline.add([(slash, 0, end), (slash + lean, CAP_HEIGHT, end),
                 (slash + lean + thickness, CAP_HEIGHT, end), (slash + thickness, 0, end)])
    return outline.add(lower_outline.shift(lower_left)), lower_left + lower_width


@glyph('½')
def onehalf(w):
    return fraction(w, small_one(w), small_two(w), 10, 33.1)


@glyph('¼')
def onequarter(w):
    return fraction(w, small_one(w), small_four(w), 10, 21.1)


@glyph('¾')
def threequarters(w):
    return fraction(w, small_three(w), small_four(w), 12.5, 21.1)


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
