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


@glyph('0')
def zero(w):
    """Narrow, with straight sides like U. O is wide and round all along, so the two differ without a mark inside."""
    width, stem, bar = 68, w.cap_stem, w.cap_bar
    across, along = width / 2, 40
    outline = Outline(oval(0, BOTTOM, width, TOP, (across, along)))
    return outline.cut(oval(stem, BOTTOM + bar, width - stem, TOP - bar, (across - stem, along - bar))), width


@glyph('1')
def one(w):
    """A stem and a straight flag, no foot: l has a tail and I is bare, so nothing else is needed.

    The flag is one slant, 16 thick. Its end is cut between upright and square, so neither corner hangs out."""
    left, slope, cut = 24.5, .62, 5.4  # cut: how far the lower corner of the flag stands back
    right = left + w.cap_stem

    def upper(x):
        return CAP_HEIGHT - (left + 3 - x) * slope

    def lower(x):
        return upper(x) - 16 * math.hypot(1, slope)

    return Outline([(left, 0, w.cap_corner), (left, lower(left), 3.6),
                    (cut, lower(cut), 6.5), (0, upper(0), 5.6),  # the end of the flag
                    (left + 3, CAP_HEIGHT, 8),
                    (right, CAP_HEIGHT, w.cap_corner), (right, 0, w.cap_corner)]), right


@glyph('2')
def two(w):
    """a bowl that runs straight into the slant of Z"""
    width, stem, bar = 64, .98 * w.cap_stem, .97 * w.cap_bar
    arm, right = 2.5, 62  # where the bowl starts and ends
    flat = 22.5  # the width of the slant on a level line
    turn = 60  # the height at which the bowl becomes the slant
    slope = (turn - bar) / (right - flat - .8)
    inner_turn = bar + 1 + slope * (right - stem)
    outer, inner = arm_end(bar)
    return Outline([(arm, TOP, outer), (right, TOP, (.58 * right, 24)), (right, turn, (17, 22)),  # outside of the bowl
                    (flat + .8, bar, 4), (width, bar, 7), (width, 0, 7), (0, 0, 9), (0, bar + 1, 9),  # the foot
                    (right - stem, inner_turn, (13, 8.5)), (right - stem, TOP - bar, (8.5, 17)),  # back inside
                    (arm, TOP - bar, inner)]), width


@glyph('3')
def three(w):
    """the right side of B with two arms and a short bar"""
    width, stem, bar = 65, .97 * w.cap_stem, w.cap_tight_bar
    upper_right = 61
    lap, half_bar = .38 * bar, .485 * bar  # lap: how far each round reaches over the waist
    bar_left = 19
    outer, inner = arm_end(bar)
    outline = Outline()
    # Each round: its right side, the end of its arm, then the heights at the arm and at the waist, outside and inside.
    for right, arm, arm_out, waist_out, arm_in, waist_in in (
            (upper_right, 2.5, TOP, WAIST - lap, TOP - bar, WAIST + half_bar),
            (width, 0, BOTTOM, WAIST + lap, BOTTOM + bar, WAIST - half_bar)):
        outside, inside = abs(arm_out - waist_out) / 2, abs(arm_in - waist_in) / 2
        outline.add([(arm, arm_out, outer), (right, arm_out, (.6 * right, outside)),
                     (right, waist_out, (outside, .5 * right, .69)), (bar_left + 6, waist_out, 0),
                     (bar_left + 6, waist_in, 0), (right - stem, waist_in, (.24 * right, inside)),
                     (right - stem, arm_in, (inside, .32 * right)), (arm, arm_in, inner)])
    outline.add(box(bar_left, WAIST - half_bar, bar_left + 20, WAIST + half_bar, [6, 0, 0, 6]))
    return outline.weld(3.4, (upper_right - 4, WAIST)), width


@glyph('4')
def four(w):
    """Closed, with one slant that is 16.3 thick all along.

    The stem is upright on both sides and a little thinner than in 1, so the tip of the counter reaches high and the
    knot at the top stays light."""
    width, stem, bar = 75, .92 * w.cap_stem, .92 * w.cap_bar
    right, left = 62, 62 - stem  # the stem
    bottom, top = 17, 17 + bar  # the bar
    peak = 50  # where the slant ends at the top
    slope = (CAP_HEIGHT - top - 1.5) / peak
    flat = 16.3 * math.hypot(1, 1 / slope)  # the width of the slant on a level line
    knot, end = .7 * w.inner_corner, w.cap_corner
    outline = Outline([(0, bottom, 9), (0, top + 1.5, 9), (peak, CAP_HEIGHT, 7.6), (right, CAP_HEIGHT, end),
                       (right, top, knot), (width, top, 7), (width, bottom, 7), (right, bottom, knot),
                       (right, 0, end), (left, 0, end), (left, bottom, knot)])
    counter = [(flat - 1.5 / slope, top, 3.7), (left, top + 1.5 + slope * (left - flat), 1.8), (left, top, 4)]
    return outline.cut(counter, handle=HANDLE), width


@glyph('5')
def five(w):
    """a firm stem corner on the left, one full bend on the right"""
    width, stem, bar = 65, .96 * w.cap_stem, .97 * w.cap_bar
    left, roof, wall = 3.5, width - 5, width - w.cap_stem  # wall: the inside of the bowl
    bowl_top = 60
    outside = (bowl_top - BOTTOM) / 2
    inside = outside - bar
    outer, inner = arm_end(bar)
    return Outline([(left, CAP_HEIGHT, w.cap_corner), (roof, CAP_HEIGHT, 7), (roof, CAP_HEIGHT - bar, 7),
                    (left + stem, CAP_HEIGHT - bar, w.inner_corner), (left + stem, bowl_top, w.inner_corner),
                    (width, bowl_top, (.6 * width, outside)), (width, BOTTOM, (outside, .6 * width)),
                    (0, BOTTOM, outer), (0, BOTTOM + bar, inner),
                    (wall, BOTTOM + bar, (.34 * width, inside)), (wall, bowl_top - bar, (inside, .32 * width)),
                    (left, bowl_top - bar, 7)]), width


def bowl_and_arm(w, bowl_top, arm_end_inset):
    """6, and 9 turned: a C whose foot closes to a bowl.

    The bowl has the bend of p, and small corners inside, where it meets the back."""
    width, stem, bar = 66, w.cap_stem, .95 * w.cap_bar
    arm = width - arm_end_inset
    outside = (bowl_top - BOTTOM) / 2
    inside, across = outside - bar, width / 2 - stem
    outer, inner = arm_end(bar)
    outline = Outline([(0, BOTTOM, (.5 * width, outside)), (0, TOP, (.5 * (TOP - BOTTOM), .56 * width)),  # the back
                       (arm, TOP, outer), (arm, TOP - bar, inner),
                       (stem, TOP - bar, (.34 * width, 18)), (stem, bowl_top, 4.4),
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
    width, bar = 62, .98 * w.cap_bar
    foot, flat = 14.5, 19.6  # where the slant stands, and its width on a level line
    slope = (CAP_HEIGHT - bar) / (width - flat - .8 - foot)
    edge = CAP_HEIGHT - bar - 1  # at its right end the bar is a touch thicker
    return Outline([(0, CAP_HEIGHT, 7), (width, CAP_HEIGHT, 9.5), (width, edge, 9.5),
                    (width - edge / slope, 0, 8), (foot, 0, 8),
                    (width - flat - .8, CAP_HEIGHT - bar, 4), (0, CAP_HEIGHT - bar, 7)]), width


@glyph('8')
def eight(w):
    """Two rounds, the upper one smaller, with the waist of B. The bends are softer there, so the notch opens."""
    width, stem, bar = 68, .95 * w.cap_stem, .98 * w.cap_tight_bar
    inset = 3  # how far the upper round stands back
    lap, half_bar, soft = .38 * bar, .485 * bar, .68

    def half(left, bottom, top):
        return width / 2 - left, (top - bottom) / 2

    lower, upper = half(0, BOTTOM, WAIST + lap), half(inset, WAIST - lap, TOP)
    outline = Outline(oval(0, BOTTOM, width, WAIST + lap, (*lower, HANDLE), (*lower, soft)),
                      oval(inset, WAIST - lap, width - inset, TOP, (*upper, soft), (*upper, HANDLE)))
    for left, bottom, top in ((stem, BOTTOM + bar, WAIST - half_bar), (inset + stem, WAIST + half_bar, TOP - bar)):
        outline.cut(oval(left, bottom, width - left, top, half(left, bottom, top)))
    return outline.weld(3.6, (5, WAIST), (width - 5, WAIST)), width


@glyph('$')
def dollar(w):
    outline, width = S(w)
    middle, thickness = width / 2, 16.2
    outline.add(*short_strokes(middle, thickness, 0, CAP_HEIGHT, 12, 6.4))
    return outline.weld(2, *crossings(edges(middle, thickness), (CAP_HEIGHT + 1, -1))), width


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
