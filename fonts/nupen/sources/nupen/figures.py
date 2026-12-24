"""The figures and $, as high as the capitals. They share their forms with the letters: 6 and 9 are one drawing, turned;
3 and 8 have the waist of B, 5 the bend of p, 2 and 7 the slant of Z, and $ is S."""
import math

from .capitals import S
from .measures import CAP_HEIGHT, OVERSHOOT
from .pen import HANDLE, Outline, glyph
from .pieces import arm_end, box
from .signs import crossings, edges, oval, short_strokes

TOP, BOTTOM = CAP_HEIGHT + OVERSHOOT, -OVERSHOOT  # of the round figures
WAIST = .53 * CAP_HEIGHT  # the middle of the bar in 3 and 8: over the half, so the upper round is the smaller one


def waist_lap(w, bar):
    """How far each round of 3 and 8 reaches over the waist. In Regular a little further, or the thin strokes leave a
    deep and pointed notch."""
    return w.at(.38, regular=.43, black=.38) * bar


def fill(w):
    """How much of its width a stroke takes, as a share of what it takes in Bold.

    The inside bend across is the outside one without the stroke: (.6 - .26 * fill(w)) * width."""
    return w.by_stem(1) / w.by_width(1)


@glyph('0')
def zero(w):
    """Narrow, with straight sides like U. O is wide and round all along, so the two differ without a mark inside."""
    width, stem, bar = w.by_width(68), w.cap_stem, w.cap_bar
    across, along = width / 2, 40
    outline = Outline(oval(0, BOTTOM, width, TOP, (across, along)))
    return outline.cut(oval(stem, BOTTOM + bar, width - stem, TOP - bar, (across - stem, along - bar))), width


@glyph('1')
def one(w):
    """A stem and a straight flag, no foot: l has a tail and I is bare, so nothing else is needed.

    The flag is one slant, a little lighter than the stem. Its end is cut between upright and square, so neither corner
    hangs out."""
    left, slope, cut = w.by_width(24.5), .62, w.by_stem(5.4)  # cut: how far the lower corner of the flag stands back
    right = left + w.cap_stem

    def upper(x):
        return CAP_HEIGHT - (left + 3 - x) * slope

    def lower(x):
        return upper(x) - w.by_stem(16) * math.hypot(1, slope)

    return Outline([(left, 0, w.cap_corner), (left, lower(left), w.by_inner_corner(3.6)),
                    (cut, lower(cut), w.by_stem(6.5)),
                    (0, upper(0), w.by_stem(5.6)),  # the end of the flag
                    (left + 3, CAP_HEIGHT, w.by_stem(8)),
                    (right, CAP_HEIGHT, w.cap_corner), (right, 0, w.cap_corner)]), right


@glyph('2')
def two(w):
    """a bowl that runs straight into the slant of Z"""
    width, stem, bar = w.by_width(64), .98 * w.cap_stem, .97 * w.cap_bar
    arm, right = 2.5, w.by_width(62)  # where the bowl starts and ends
    flat = w.by_stem(22.5)  # the width of the slant on a level line
    turn = 60  # the height at which the bowl becomes the slant
    slope = (turn - bar) / (right - flat - .8)
    inner_turn = bar + 1 + slope * (right - stem)
    # The inside bends hold what the stroke leaves of the outside ones.
    inner_lower = w.at(13, regular=15, black=10), w.at(8.5, regular=14, black=6)
    inner_upper = w.at(8.5, regular=14, black=6), w.at(17, regular=21, black=13)
    end = w.by_stem(7)
    outer, inner = arm_end(bar)
    return Outline([(arm, TOP, outer), (right, TOP, (.58 * right, 24)), (right, turn, (17, 22)),  # outside of the bowl
                    (flat + .8, bar, w.by_inner_corner(4)), (width, bar, end), (width, 0, end),  # the foot
                    (0, 0, w.by_stem(9)), (0, bar + 1, w.by_stem(9)),
                    (right - stem, inner_turn, inner_lower), (right - stem, TOP - bar, inner_upper),  # back inside
                    (arm, TOP - bar, inner)]), width


@glyph('3')
def three(w):
    """the right side of B with two arms and a short bar"""
    width, stem, bar = w.by_width(65), .97 * w.cap_stem, w.cap_tight_bar
    upper_right = w.by_width(61)
    lap, half_bar = waist_lap(w, bar), .485 * bar
    bar_left = w.by_width(19)
    waist_bend, arm_bend = .5 - .26 * fill(w), .6 - .28 * fill(w)  # inside, as shares of the width
    outer, inner = arm_end(bar)
    outline = Outline()
    # Each round: its right side, the end of its arm, then the heights at the arm and at the waist, outside and inside.
    for right, arm, arm_out, waist_out, arm_in, waist_in in (
            (upper_right, 2.5, TOP, WAIST - lap, TOP - bar, WAIST + half_bar),
            (width, 0, BOTTOM, WAIST + lap, BOTTOM + bar, WAIST - half_bar)):
        outside, inside = abs(arm_out - waist_out) / 2, abs(arm_in - waist_in) / 2
        outline.add([(arm, arm_out, outer), (right, arm_out, (.6 * right, outside)),
                     (right, waist_out, (outside, .5 * right, .69)), (bar_left + 6, waist_out, 0),
                     (bar_left + 6, waist_in, 0), (right - stem, waist_in, (waist_bend * right, inside)),
                     (right - stem, arm_in, (inside, arm_bend * right)), (arm, arm_in, inner)])
    outline.add(box(bar_left, WAIST - half_bar, bar_left + 20, WAIST + half_bar, [w.by_bar(6), 0, 0, w.by_bar(6)]))
    return outline.weld(w.at(3.4, regular=3.9, black=4), (upper_right - 4, WAIST)), width


@glyph('4')
def four(w):
    """Closed, with one slant of the same thickness all along.

    The stem is upright on both sides and a little thinner than in 1, so the tip of the counter reaches high and the
    knot at the top stays light."""
    light = w.at(1, regular=1, black=.92)  # three strokes close the counter, so in Black they are lighter
    width, stem, bar = w.by_width(75), light * .92 * w.cap_stem, light * .92 * w.cap_bar
    right = w.by_width(62)
    left = right - stem
    bottom = w.at(17, regular=17, black=15.4)  # of the bar
    top = bottom + bar
    peak = right - w.by_stem(12)  # where the slant ends at the top
    slope = (CAP_HEIGHT - top - 1.5) / peak
    flat = light * w.by_stem(16.3) * math.hypot(1, 1 / slope)  # the width of the slant on a level line
    knot, end = .7 * w.inner_corner, light * w.cap_corner
    point, arm = w.by_stem(9), w.by_bar(7)
    outline = Outline([(0, bottom, point), (0, top + 1.5, point),
                       (peak, CAP_HEIGHT, w.by_stem(7.6)), (right, CAP_HEIGHT, end),
                       (right, top, knot), (width, top, arm), (width, bottom, arm), (right, bottom, knot),
                       (right, 0, end), (left, 0, end), (left, bottom, knot)])
    counter = [(flat - 1.5 / slope, top, 3.7), (left, top + 1.5 + slope * (left - flat), 1.8), (left, top, 4)]
    return outline.cut(counter, handle=HANDLE), width


@glyph('5')
def five(w):
    """a firm stem corner on the left, one full bend on the right"""
    width, stem, bar = w.by_width(65), .96 * w.cap_stem, .97 * w.cap_bar
    left, roof, wall = 3.5, width - w.by_width(5), width - w.cap_stem  # wall: the inside of the bowl
    bowl_top = 60
    outside = (bowl_top - BOTTOM) / 2
    inside = outside - bar
    lower_bend, upper_bend = .6 - .26 * fill(w), .6 - .28 * fill(w)  # inside, as shares of the width
    end = w.by_bar(7)
    outer, inner = arm_end(bar)
    return Outline([(left, CAP_HEIGHT, w.cap_corner), (roof, CAP_HEIGHT, end), (roof, CAP_HEIGHT - bar, end),
                    (left + stem, CAP_HEIGHT - bar, w.inner_corner), (left + stem, bowl_top, w.inner_corner),
                    (width, bowl_top, (.6 * width, outside)), (width, BOTTOM, (outside, .6 * width)),
                    (0, BOTTOM, outer), (0, BOTTOM + bar, inner),
                    (wall, BOTTOM + bar, (lower_bend * width, inside)),
                    (wall, bowl_top - bar, (inside, upper_bend * width)),
                    (left, bowl_top - bar, end)]), width


def bowl_and_arm(w, bowl_top, arm_end_inset):
    """6, and 9 turned: a C whose foot closes to a bowl.

    The bowl has the bend of p, and small corners inside, where it meets the back."""
    width = w.by_width(66)
    stem, bar = w.at(1, regular=1, black=.95) * w.cap_stem, w.at(.95, regular=.95, black=.91) * w.cap_bar
    arm = width - arm_end_inset
    outside = (bowl_top - BOTTOM) / 2
    inside, across = outside - bar, width / 2 - stem
    outer, inner = arm_end(bar)
    outline = Outline([(0, BOTTOM, (.5 * width, outside)), (0, TOP, (.5 * (TOP - BOTTOM), .56 * width)),  # the back
                       (arm, TOP, outer), (arm, TOP - bar, inner),
                       (stem, TOP - bar, ((.56 - .22 * fill(w)) * width, w.at(18, regular=21, black=15))),
                       (stem, bowl_top, w.by_inner_corner(4.4)),
                       (width, bowl_top, (.58 * width, outside)), (width, BOTTOM, (outside, .5 * width))])
    outline.cut([(stem, BOTTOM + bar, (across, inside)), (stem, bowl_top - bar, w.inner_corner),
                 (width - stem, bowl_top - bar, (.62 * width - 1.1 * stem, inside)),
                 (width - stem, BOTTOM + bar, (inside, across))])
    return outline, width


@glyph('6')
def six(w):
    return bowl_and_arm(w, 59.5, 5)


@glyph('9')
def nine(w):
    """6 turned, with a slightly smaller bowl and a longer arm"""
    outline, width = bowl_and_arm(w, 57.6, 3.6)
    return outline.turn(width, CAP_HEIGHT), width


@glyph('7')
def seven(w):
    width, bar = w.by_width(62), .98 * w.cap_bar
    foot, flat = w.by_width(14.5), w.by_stem(19.6)  # where the slant stands, and its width on a level line
    slope = (CAP_HEIGHT - bar) / (width - flat - .8 - foot)
    edge = CAP_HEIGHT - bar - 1  # at its right end the bar is a touch thicker
    end, turn, stand = w.by_bar(7), w.by_stem(9.5), w.by_stem(8)
    return Outline([(0, CAP_HEIGHT, end), (width, CAP_HEIGHT, turn), (width, edge, turn),
                    (width - edge / slope, 0, stand), (foot, 0, stand),
                    (width - flat - .8, CAP_HEIGHT - bar, w.by_inner_corner(4)), (0, CAP_HEIGHT - bar, end)]), width


@glyph('8')
def eight(w):
    """Two rounds, the upper one smaller, with the waist of B. The bends are softer there, so the notch opens."""
    width, stem, bar = w.by_width(68), w.at(.95, regular=.95, black=.91) * w.cap_stem, .98 * w.cap_tight_bar
    inset = 3  # how far the upper round stands back
    lap, half_bar, soft = waist_lap(w, bar), .485 * bar, .68

    def half(left, bottom, top):
        return width / 2 - left, (top - bottom) / 2

    lower, upper = half(0, BOTTOM, WAIST + lap), half(inset, WAIST - lap, TOP)
    outline = Outline(oval(0, BOTTOM, width, WAIST + lap, (*lower, HANDLE), (*lower, soft)),
                      oval(inset, WAIST - lap, width - inset, TOP, (*upper, soft), (*upper, HANDLE)))
    for left, bottom, top in ((stem, BOTTOM + bar, WAIST - half_bar), (inset + stem, WAIST + half_bar, TOP - bar)):
        outline.cut(oval(left, bottom, width - left, top, half(left, bottom, top)))
    return outline.weld(w.at(3.6, regular=4, black=4), (5, WAIST), (width - 5, WAIST)), width


@glyph('$')
def dollar(w):
    outline, width = S(w)
    middle, thickness = width / 2, w.at(1, regular=1, black=.92) * w.by_stem(16.2)
    outline.add(*short_strokes(middle, thickness, 0, CAP_HEIGHT, 12, w.by_stem(6.4)))
    places = crossings(edges(middle, thickness), (CAP_HEIGHT + 1, -1))
    return outline.weld(w.at(2, regular=2, black=2.4), *places), width


# ---------- spacing
SIDES = {
    '0': (7.8, 7.8),
    '1': (3.4, 9.4),
    '2': (5, 4.4),
    '3': (5, 6.4),
    '4': (4.6, 4),
    '5': (6, 6.4),
    '6': (7, 6.6),
    '7': (3.8, 3.6),
    '8': (6.2, 6.2),
    '9': (6.6, 7),
    '$': (5.4, 5.4),
}
KERN = [
    ('1', '1', -3),
    ('1', '4', -2.6),
    ('4', '4', 1.8),
    ('4', '1 7', -2),
    ('7', '4', -7.8),
    ('7', '0 6 9', -2.5),
    ('7', '1', 2.4),
    ('7', '7 %', 3),
    ('7', '. ,', -11.5),
    ('. ,', '1', -7),
    ('. ,', '7', -4),
    ('-', '1', -4),
    ('6', '-', 1.5),
]
