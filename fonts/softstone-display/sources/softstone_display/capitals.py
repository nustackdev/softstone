"""The capitals, in the order they are built.

The pieces are those of the small letters, with strokes a touch heavier: a larger letter with the same strokes looks
too light. Where a capital has the form of its small letter, both are drawn by one function from lowercase.py.

1. Straight. I H T L E F are stems and arms.
2. The bend. U and J turn it at the foot, D P R B close it against the stem.
3. The rounds. O Q C G S go a little over the lines.
4. The slants. V W X Z M N Y K A have the ends of a stem.
"""
from .lowercase import cross, double_bend, double_vee, level_cut, vee, zed
from .measures import CAP_HEIGHT, OVERSHOOT
from .pen import HANDLE, Outline, flipped, glyph, mirrored, turned, x_on_line
from .pieces import arm_end, bowl, box, open_round, ring


def upright(w):
    """the stem of a capital"""
    return box(0, 0, w.cap_stem, CAP_HEIGHT, w.cap_corner)


def flat_end(w):
    """the corner at the end of a straight arm: E F L T"""
    return .42 * w.cap_bar


def arm_bar(w):
    """how thick the arms of E and F are: three of them share one height, so a heavy weight gives some back"""
    return w.at(1, regular=1, black=.92) * w.cap_bar


def slant(w, bold):
    """How wide a slanted stroke is, found for Bold. Slants meet in narrow corners, so in a heavy weight they give some
    of it back, and the white between them stays."""
    return w.at(1, regular=1, black=.94) * w.by_stem(bold)


# ---------- 1. straight: I H T L E F
@glyph('I')
def I(w):
    """No serifs: l has a foot and 1 a flag, so the bare stem is free for I."""
    return Outline(upright(w)), w.cap_stem


@glyph('H')
def H(w):
    """The bar lies a little above the middle, where it looks centred."""
    width = w.by_width(75.6)
    over, under = .525 * CAP_HEIGHT + w.cap_bar / 2, .525 * CAP_HEIGHT - w.cap_bar / 2
    joint = .88 * w.inner_corner
    left = [
        (0, 0, w.cap_corner),
        (0, CAP_HEIGHT, w.cap_corner),
        (w.cap_stem, CAP_HEIGHT, w.cap_corner),
        (w.cap_stem, over, joint),
    ]
    under_bar = [
        (w.cap_stem, under, joint),
        (w.cap_stem, 0, w.cap_corner),
    ]
    return Outline([*left, *mirrored(left, width), *mirrored(under_bar, width), *under_bar]), width


@glyph('T')
def T(w):
    width = w.by_width(69.3)
    left, right = (width - w.cap_stem) / 2, (width + w.cap_stem) / 2  # the sides of the stem
    under, end, joint = CAP_HEIGHT - w.cap_bar, flat_end(w), .88 * w.inner_corner
    return Outline([
        (0, CAP_HEIGHT, end),
        (width, CAP_HEIGHT, end),
        (width, under, end),
        (right, under, joint),
        (right, 0, w.cap_corner),
        (left, 0, w.cap_corner),
        (left, under, joint),
        (0, under, end),
    ]), width


@glyph('L')
def L(w):
    width = w.by_width(56.5)
    return Outline([
        (0, 0, w.cap_corner),
        (0, CAP_HEIGHT, w.cap_corner),
        (w.cap_stem, CAP_HEIGHT, w.cap_corner),
        (w.cap_stem, w.cap_bar, w.inner_corner),
        (width, w.cap_bar, flat_end(w)),
        (width, 0, flat_end(w)),
    ]), width


def upper_arms(w, right):
    """The stem of E and F with the top arm, which ends at right, and the middle arm.

    The middle arm is shorter, a little thinner and above the middle, so the letter does not look top heavy."""
    middle, half = .53 * CAP_HEIGHT, .465 * arm_bar(w)
    end = flat_end(w)
    return [
        (0, 0, w.cap_corner),
        (0, CAP_HEIGHT, w.cap_corner),
        (right, CAP_HEIGHT, end),
        (right, CAP_HEIGHT - arm_bar(w), end),
        (w.cap_stem, CAP_HEIGHT - arm_bar(w), w.inner_corner),
        (w.cap_stem, middle + half, w.inner_corner),
        (right - 6.5, middle + half, end),
        (right - 6.5, middle - half, end),
        (w.cap_stem, middle - half, w.inner_corner),
    ]


@glyph('E')
def E(w):
    """The foot is the longest arm: the letter stands on it."""
    width = w.by_width(60)
    foot = [
        (w.cap_stem, arm_bar(w), w.inner_corner),
        (width, arm_bar(w), flat_end(w)),
        (width, 0, flat_end(w)),
    ]
    return Outline([*upper_arms(w, width - 2), *foot]), width


@glyph('F')
def F(w):
    width = w.by_width(57)
    return Outline([*upper_arms(w, width), (w.cap_stem, 0, w.cap_corner)]), width


# ---------- 2. the bend: U J D P R B
@glyph('U')
def U(w):
    """u in capital size: the bend on the left, the firm stem on the right."""
    width, turn = w.by_width(75), 42  # turn: how high up the bend starts
    outside = .62 * width, turn
    inside = width - 2 * w.cap_stem - w.inner_corner, turn - w.cap_bar
    return Outline([
        (width, CAP_HEIGHT, w.cap_corner),
        (width, 0, w.cap_corner),
        (0, 0, outside),
        (0, CAP_HEIGHT, w.cap_corner),
        (w.cap_stem, CAP_HEIGHT, w.cap_corner),
        (w.cap_stem, w.cap_bar, flipped(inside)),
        (width - w.cap_stem, w.cap_bar, w.inner_corner),
        (width - w.cap_stem, CAP_HEIGHT, w.cap_corner),
    ]), width


@glyph('J')
def J(w):
    """The bend turns to the other side and ends in the arm of c."""
    width = w.by_width(54)
    outer, inner = arm_end(w.cap_bar)
    across, up = w.by_width(42), .7 * width  # the outside bend
    inside = across - w.by_stem(23), up - w.by_bar(13.8)
    return Outline([
        (0, w.cap_bar, inner),
        (width - w.cap_stem, w.cap_bar, inside),
        (width - w.cap_stem, CAP_HEIGHT, w.cap_corner),
        (width, CAP_HEIGHT, w.cap_corner),
        (width, 0, (across, up)),
        (0, 0, outer),
    ]), width


def stem_and_bowl(w, width, bottom=0, foot=1):
    """a stem with one closed bowl that hangs from the top: D P R. foot: see bowl"""
    return Outline(upright(w), bowl(0, bottom, width, CAP_HEIGHT, w.cap_stem, w.cap_bar, w.inner_corner, 'right',
                                    foot=foot))


@glyph('D')
def D(w):
    width = w.by_width(79.5)
    return stem_and_bowl(w, width), width


@glyph('P')
def P(w):
    """Nothing stands below the bowl, so it is deeper than the one of R."""
    width, bottom = w.at(67.5, regular=63, black=75.5), w.at(36, regular=37, black=31)
    return stem_and_bowl(w, width, bottom).weld(w.by_inner_corner(3.1), (w.cap_stem, bottom)), width


@glyph('R')
def R(w):
    """The leg leaves the bowl where it turns and steps out wider than the bowl: a firm stand."""
    width, bottom = w.at(75.5, regular=70.5, black=85.2), w.at(38, regular=39.5, black=35)
    hidden = bottom + .6 * w.cap_bar  # the leg starts inside the lower stroke of the bowl
    top, flat, end = w.by_width(54), w.by_stem(20.1), w.by_stem(8.4)  # flat: the width of the leg on a level line
    leg = [(top - flat, hidden, 0), (top, hidden, 0), (width, 0, end), (width - flat, 0, end)]
    # The leg of a light R stands further out, so the bowl stays level a little longer, up to where the leg leaves it.
    outline = stem_and_bowl(w, w.by_width(67), bottom, foot=w.at(1, regular=.74, black=1)).add(leg)
    outline.weld(w.by_inner_corner(2.2), (w.by_width(57), bottom + 3))  # bowl and leg, a small tight corner
    outline.weld(w.at(3, regular=2.3, black=2.2), (top - flat + 4.1, bottom))
    outline.weld(w.at(3.1, regular=2.4, black=2.4), (w.cap_stem, bottom))
    return outline, width


@glyph('B')
def B(w):
    """Two bowls. They overlap by less than a bar is thick, so the waist is clearly cut in. The upper one is smaller."""
    width, upper_width = w.by_width(71), w.by_width(66.4)
    bar, middle = w.cap_tight_bar, .528 * CAP_HEIGHT
    overlap, half = .38 * bar, .485 * bar  # half of the overlap, half of the middle stroke
    across = .62 * width - 1.1 * w.cap_stem  # the inside bend

    outline = Outline(upright(w))
    for right, bottom, top in ((width, 0, middle + overlap), (upper_width, middle - overlap, CAP_HEIGHT)):
        outside = .62 * right, (top - bottom) / 2
        outline.add([
            (.6 * w.cap_stem, bottom, 0),
            (.6 * w.cap_stem, top, 0),
            (right, top, outside),
            (right, bottom, flipped(outside)),
        ])
    for right, bottom, top in ((width, bar, middle - half), (upper_width, middle + half, CAP_HEIGHT - bar)):
        inside = across, (top - bottom) / 2
        outline.cut([
            (w.cap_stem, bottom, w.inner_corner),
            (w.cap_stem, top, w.inner_corner),
            (right - w.cap_stem, top, inside),
            (right - w.cap_stem, bottom, flipped(inside)),
        ])
    return outline.weld(w.at(3, regular=2.75, black=3.8), (upper_width - 4, middle)), width


# ---------- 3. the rounds: O Q C G S
@glyph('O')
def O(w):
    width = 1.38 * w.width
    return ring(0, -OVERSHOOT, width, CAP_HEIGHT + OVERSHOOT, w.cap_stem, w.cap_bar), width


@glyph('Q')
def Q(w):
    """An O with a straight tail as heavy as a leg. The tail stays out of the counter."""
    width, right, flat, end = w.by_width(87), w.by_width(99.5), slant(w, 22.5), w.by_stem(7.8)
    left = right - flat
    tail = [(left - 15, 16, 0), (right - 19.5, 22, 0), (right, -11.5, end), (left, -11.5, end)]
    outline = ring(0, -OVERSHOOT, width, CAP_HEIGHT + OVERSHOOT, w.cap_stem, w.cap_bar).add(tail)
    return outline.weld(w.by_inner_corner(3.6), (right - 9.5, 17)).weld(w.by_inner_corner(3), (left - 6, 1)), width


@glyph('C')
def C(w):
    width = w.by_width(74)
    return Outline(open_round(width, -OVERSHOOT, CAP_HEIGHT + OVERSHOOT, w.cap_stem, w.cap_bar)), width


@glyph('G')
def G(w):
    """C on the left, the firm corner of a on the right.

    The bar is a clear flat arm, long enough that its end and the inside corner under it never touch. It lies just
    above the middle, so the mouth stays open. The foot is flat, so it stands on the line and not below it."""
    width, arm = w.by_width(78), w.by_width(74)
    top, half = CAP_HEIGHT + OVERSHOOT, (CAP_HEIGHT + OVERSHOOT) / 2
    bar_left = w.at(40.5, regular=38, black=43.5)
    bar_top, bar_bottom = w.at(52, regular=50, black=55.2), w.at(36.3, regular=39, black=37.6)
    bar_end = w.by_bar(6)
    outside = .56 * width, half
    inside = .56 * width - 1.05 * w.cap_stem, half - w.cap_bar
    outer, inner = arm_end(w.cap_bar)
    return Outline([
        (0, top, flipped(outside)),
        (arm, top, outer),
        (arm, top - w.cap_bar, inner),
        (w.cap_stem, top - w.cap_bar, inside),
        (w.cap_stem, w.cap_bar, flipped(inside)),
        (width - w.cap_stem, w.cap_bar, w.inner_corner),
        (width - w.cap_stem, bar_bottom, .88 * w.inner_corner),
        (bar_left, bar_bottom, bar_end),
        (bar_left, bar_top, bar_end),
        (width, bar_top, w.cap_corner),
        (width, 0, w.cap_corner),
        (0, 0, outside),
    ]), width


@glyph('S')
def S(w):
    width = w.by_width(68)
    return Outline(double_bend(width, CAP_HEIGHT, .97 * w.cap_stem, w.cap_tight_bar,
                               lean=.12, across=.53, back=5, inset=2,
                               lift=w.at(1.8, regular=1.8, black=1.2))), width


# ---------- 4. the slants: V W X Z M N Y K A
# As in the small letters, the numbers were found by eye for Bold. In a light weight the white goes deeper into the
# corners, in a heavy one less deep, so the strokes keep their weight up to where they meet.
@glyph('V')
def V(w):
    width = w.by_width(80)
    notch = 2.4, w.at(32, regular=21.5, black=38), w.by_inner_corner(3.9)
    return Outline(vee(width, CAP_HEIGHT, top=slant(w, 19.2), foot=slant(w, 15.6), notch=notch,
                       corners=(w.by_stem(8.6), w.by_stem(7)))), width


@glyph('W')
def W(w):
    width = w.by_width(122)
    return Outline(double_vee(width, CAP_HEIGHT, top=slant(w, 18.3), foot=slant(w, 15.2), gap=1.2,
                              notch_y=w.at(35, regular=24.5, black=41), peak_y=w.at(62.5, regular=73, black=56),
                              corners=(w.by_stem(8), w.by_stem(6.6), w.by_inner_corner(3.6)))), width


@glyph('X')
def X(w):
    width = w.by_width(81)
    return Outline(cross(width, CAP_HEIGHT, slant(w, 19.2), w.by_stem(8))), width


@glyph('Z')
def Z(w):
    width = w.by_width(67)
    return Outline(zed(width, CAP_HEIGHT, w.by_bar(16.7), slant=slant(w, 21.8), indent=(3.8, 3),
                       corners=(w.by_bar(7), w.by_stem(9.5), w.by_inner_corner(4)))), width


@glyph('M')
def M(w):
    """The slants start inside the stems and meet above the line, so the shoulders stay light."""
    width, stem = w.at(96, regular=89.6, black=107), slant(w, 18.4)
    middle = width / 2
    left = [
        (stem, 0, w.cap_corner),
        (0, 0, w.cap_corner),
        (0, CAP_HEIGHT, w.cap_corner),
        (slant(w, 13.5), CAP_HEIGHT, w.by_stem(7.4)),
        (middle - 1.2, w.at(50, regular=41, black=50.5), w.by_inner_corner(3.7)),
    ]
    under = [
        (middle - slant(w, 6.8), w.at(21, regular=22, black=19.5), w.by_stem(6)),
        (stem, w.at(64, regular=73, black=59), w.by_inner_corner(2)),
    ]
    return Outline([*left, *mirrored(left, width), *mirrored(under, width), *under]), width


@glyph('N')
def N(w):
    """One half, used twice: turned upside down, N is the same letter."""
    width, stem = w.at(77, regular=71.9, black=86), slant(w, 18)
    half = [
        (0, 0, w.cap_corner),
        (0, CAP_HEIGHT, w.cap_corner),
        (slant(w, 12.6), CAP_HEIGHT, w.by_stem(7.2)),
        (width - stem, w.at(34.5, regular=23.6, black=39), w.by_inner_corner(1.8)),
        (width - stem, CAP_HEIGHT, w.cap_corner),
    ]
    return Outline([*half, *turned(half, width, CAP_HEIGHT)]), width


@glyph('Y')
def Y(w):
    width = w.by_width(78)
    middle = width / 2
    left = [
        (middle - w.cap_stem / 2, 0, w.cap_corner),
        (middle - w.cap_stem / 2, w.at(37, regular=38, black=34), w.by_stem(5)),
        (0, CAP_HEIGHT, w.by_stem(8.6)),
        (slant(w, 20.4), CAP_HEIGHT, w.by_stem(8.6)),
        (middle - 1.2, w.at(57, regular=51.5, black=59), w.by_inner_corner(3.9)),
    ]
    return Outline([*left, *mirrored(left, width)]), width


@glyph('K')
def K(w):
    """Arm and leg start at one point well outside the stem. So both keep their weight, and only a short neck touches
    the stem."""
    width, arm_end_x = w.by_width(79), w.by_width(72)  # the leg steps out further than the arm
    meet_x, meet_y = w.at(34, regular=22.5, black=44), 52
    end, joint = w.by_stem(7.8), w.by_inner_corner(3)

    # How far arm and leg move across for one step up, and how wide they are when cut level.
    arm_slope = (arm_end_x - meet_x) / (CAP_HEIGHT - meet_y)
    leg_slope = (width - meet_x) / meet_y
    arm = level_cut(slant(w, 17), arm_slope, 1)
    leg = level_cut(slant(w, 18.4), leg_slope, 1)

    # Where the left edges of arm and leg reach the stem; the neck is pinched by 2 on both sides.
    neck_top = meet_y + (w.cap_stem - meet_x + arm) / arm_slope - 2
    neck_bottom = (width - leg - w.cap_stem) / leg_slope + 2

    return Outline([
        (0, 0, w.cap_corner),
        (0, CAP_HEIGHT, w.cap_corner),
        (w.cap_stem, CAP_HEIGHT, w.cap_corner),
        (w.cap_stem, neck_top, joint),
        (arm_end_x - arm, CAP_HEIGHT, end),
        (arm_end_x, CAP_HEIGHT, end),
        (meet_x, meet_y, joint),
        (width, 0, end),
        (width - leg, 0, end),
        (w.cap_stem, neck_bottom, joint),
        (w.cap_stem, 0, w.cap_corner),
    ]), width


@glyph('A')
def A(w):
    """The bar lies low, so the closed counter gets enough white. The counter is flat at its tip and stays open."""
    width, foot = w.at(82, regular=76.5, black=91), slant(w, 19.3)
    end = w.by_stem(8.4)
    middle = width / 2
    tip = middle - 1.7, w.at(.692, regular=.785, black=.665) * CAP_HEIGHT
    bar_bottom = w.at(.20, regular=.21, black=.178) * CAP_HEIGHT
    bar_top = bar_bottom + w.at(1, regular=1, black=.83) * w.by_bar(15.6)

    def inner_edge(y):
        """x on the inner edge of the left stroke"""
        return x_on_line((foot, 0), tip, y)

    left = [
        (inner_edge(bar_bottom), bar_bottom, w.by_inner_corner(3.6)),
        (foot, 0, w.at(8.4, regular=5.7, black=8.8)),  # under the bar a straight piece of the leg has to stay
        (0, 0, end),
        (middle - slant(w, 7.8), CAP_HEIGHT, end),
    ]
    counter = [
        (inner_edge(bar_top), bar_top, w.by_inner_corner(4.4)),
        (*tip, w.by_inner_corner(3.7)),
    ]
    return Outline([*left, *mirrored(left, width)]).cut([*counter, *mirrored(counter, width)], handle=HANDLE), width
