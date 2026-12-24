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


# ---------- 1. straight: I H T L E F
@glyph('I')
def I(w):
    """No serifs: l has a foot and 1 a flag, so the bare stem is free for I."""
    return Outline(upright(w)), w.cap_stem


@glyph('H')
def H(w):
    """The bar lies a little above the middle, where it looks centred."""
    width = 75.6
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
    width = 69.3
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
    width = 56.5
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
    middle, half = .53 * CAP_HEIGHT, .465 * w.cap_bar
    end = flat_end(w)
    return [
        (0, 0, w.cap_corner),
        (0, CAP_HEIGHT, w.cap_corner),
        (right, CAP_HEIGHT, end),
        (right, CAP_HEIGHT - w.cap_bar, end),
        (w.cap_stem, CAP_HEIGHT - w.cap_bar, w.inner_corner),
        (w.cap_stem, middle + half, w.inner_corner),
        (right - 6.5, middle + half, end),
        (right - 6.5, middle - half, end),
        (w.cap_stem, middle - half, w.inner_corner),
    ]


@glyph('E')
def E(w):
    """The foot is the longest arm: the letter stands on it."""
    width = 60
    foot = [
        (w.cap_stem, w.cap_bar, w.inner_corner),
        (width, w.cap_bar, flat_end(w)),
        (width, 0, flat_end(w)),
    ]
    return Outline([*upper_arms(w, width - 2), *foot]), width


@glyph('F')
def F(w):
    width = 57
    return Outline([*upper_arms(w, width), (w.cap_stem, 0, w.cap_corner)]), width


# ---------- 2. the bend: U J D P R B
@glyph('U')
def U(w):
    """u in capital size: the bend on the left, the firm stem on the right."""
    width, turn = 75, 42  # turn: how high up the bend starts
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
    width = 54
    outer, inner = arm_end(w.cap_bar)
    return Outline([
        (0, w.cap_bar, inner),
        (width - w.cap_stem, w.cap_bar, (19, 24)),
        (width - w.cap_stem, CAP_HEIGHT, w.cap_corner),
        (width, CAP_HEIGHT, w.cap_corner),
        (width, 0, (42, .7 * width)),
        (0, 0, outer),
    ]), width


def stem_and_bowl(w, width, bottom=0):
    """a stem with one closed bowl that hangs from the top: D P R"""
    return Outline(upright(w), bowl(0, bottom, width, CAP_HEIGHT, w.cap_stem, w.cap_bar, w.inner_corner, 'right'))


@glyph('D')
def D(w):
    width = 79.5
    return stem_and_bowl(w, width), width


@glyph('P')
def P(w):
    """Nothing stands below the bowl, so it is deeper than the one of R."""
    width, bottom = 67.5, 36
    return stem_and_bowl(w, width, bottom).weld(3.1, (w.cap_stem, bottom)), width


@glyph('R')
def R(w):
    """The leg leaves the bowl where it turns and steps out wider than the bowl: a firm stand."""
    width, bottom = 75.5, 38
    hidden = bottom + .6 * w.cap_bar  # the leg starts inside the lower stroke of the bowl
    leg = [(33.9, hidden, 0), (54, hidden, 0), (width, 0, 8.4), (55.4, 0, 8.4)]
    outline = stem_and_bowl(w, 67, bottom).add(leg)
    outline.weld(2.2, (57, bottom + 3))  # bowl and leg, a small tight corner
    outline.weld(3, (38, bottom))
    outline.weld(3.1, (w.cap_stem, bottom))
    return outline, width


@glyph('B')
def B(w):
    """Two bowls. They overlap by less than a bar is thick, so the waist is clearly cut in. The upper one is smaller."""
    width, upper_width = 71, 66.4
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
    return outline.weld(3, (upper_width - 4, middle)), width


# ---------- 3. the rounds: O Q C G S
@glyph('O')
def O(w):
    width = 1.38 * w.width
    return ring(0, -OVERSHOOT, width, CAP_HEIGHT + OVERSHOOT, w.cap_stem, w.cap_bar), width


@glyph('Q')
def Q(w):
    """An O with a straight tail as heavy as a leg. The tail stays out of the counter."""
    width = 87
    tail = [(62, 16, 0), (80, 22, 0), (99.5, -11.5, 7.8), (77, -11.5, 7.8)]
    outline = ring(0, -OVERSHOOT, width, CAP_HEIGHT + OVERSHOOT, w.cap_stem, w.cap_bar).add(tail)
    return outline.weld(3.6, (90, 17)).weld(3, (71, 1)), width


@glyph('C')
def C(w):
    width = 74
    return Outline(open_round(width, -OVERSHOOT, CAP_HEIGHT + OVERSHOOT, w.cap_stem, w.cap_bar)), width


@glyph('G')
def G(w):
    """C on the left, the firm corner of a on the right.

    The bar is a clear flat arm, long enough that its end and the inside corner under it never touch. It lies just
    above the middle, so the mouth stays open. The foot is flat, so it stands on the line and not below it."""
    width, arm = 78, 74
    top, half = CAP_HEIGHT + OVERSHOOT, (CAP_HEIGHT + OVERSHOOT) / 2
    bar_left, bar_top, bar_bottom = 40.5, 52, 36.3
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
        (bar_left, bar_bottom, 6),
        (bar_left, bar_top, 6),
        (width, bar_top, w.cap_corner),
        (width, 0, w.cap_corner),
        (0, 0, outside),
    ]), width


@glyph('S')
def S(w):
    width = 68
    return Outline(double_bend(width, CAP_HEIGHT, .97 * w.cap_stem, w.cap_tight_bar,
                               lean=.12, across=.53, back=5, inset=2, lift=1.8)), width


# ---------- 4. the slants: V W X Z M N Y K A
# As in the small letters, the numbers were found by eye for Bold.
@glyph('V')
def V(w):
    width = 80
    return Outline(vee(width, CAP_HEIGHT, top=19.2, foot=15.6, notch=(2.4, 32, 3.9), corners=(8.6, 7))), width


@glyph('W')
def W(w):
    width = 122
    return Outline(double_vee(width, CAP_HEIGHT, top=18.3, foot=15.2, gap=1.2, notch_y=35, peak_y=62.5,
                              corners=(8, 6.6, 3.6))), width


@glyph('X')
def X(w):
    width = 81
    return Outline(cross(width, CAP_HEIGHT, 19.2, 8)), width


@glyph('Z')
def Z(w):
    width = 67
    return Outline(zed(width, CAP_HEIGHT, 16.7, slant=21.8, indent=(3.8, 3), corners=(7, 9.5, 4))), width


@glyph('M')
def M(w):
    """The slants start inside the stems and meet above the line, so the shoulders stay light."""
    width, stem = 96, 18.4
    middle = width / 2
    left = [
        (stem, 0, w.cap_corner),
        (0, 0, w.cap_corner),
        (0, CAP_HEIGHT, w.cap_corner),
        (13.5, CAP_HEIGHT, 7.4),
        (middle - 1.2, 50, 3.7),
    ]
    under = [
        (middle - 6.8, 21, 6),
        (stem, 64, 2),
    ]
    return Outline([*left, *mirrored(left, width), *mirrored(under, width), *under]), width


@glyph('N')
def N(w):
    """One half, used twice: turned upside down, N is the same letter."""
    width, stem = 77, 18
    half = [
        (0, 0, w.cap_corner),
        (0, CAP_HEIGHT, w.cap_corner),
        (12.6, CAP_HEIGHT, 7.2),
        (width - stem, 34.5, 1.8),
        (width - stem, CAP_HEIGHT, w.cap_corner),
    ]
    return Outline([*half, *turned(half, width, CAP_HEIGHT)]), width


@glyph('Y')
def Y(w):
    width = 78
    middle = width / 2
    left = [
        (middle - w.cap_stem / 2, 0, w.cap_corner),
        (middle - w.cap_stem / 2, 37, 5),
        (0, CAP_HEIGHT, 8.6),
        (20.4, CAP_HEIGHT, 8.6),
        (middle - 1.2, 57, 3.9),
    ]
    return Outline([*left, *mirrored(left, width)]), width


@glyph('K')
def K(w):
    """Arm and leg start at one point well outside the stem. So both keep their weight, and only a short neck touches
    the stem."""
    width, arm_end_x = 79, 72  # the leg steps out further than the arm
    meet_x, meet_y = 34, 52

    # How far arm and leg move across for one step up, and how wide they are when cut level.
    arm_slope = (arm_end_x - meet_x) / (CAP_HEIGHT - meet_y)
    leg_slope = (width - meet_x) / meet_y
    arm = level_cut(17, arm_slope, 1)
    leg = level_cut(18.4, leg_slope, 1)

    # Where the left edges of arm and leg reach the stem; the neck is pinched by 2 on both sides.
    neck_top = meet_y + (w.cap_stem - meet_x + arm) / arm_slope - 2
    neck_bottom = (width - leg - w.cap_stem) / leg_slope + 2

    return Outline([
        (0, 0, w.cap_corner),
        (0, CAP_HEIGHT, w.cap_corner),
        (w.cap_stem, CAP_HEIGHT, w.cap_corner),
        (w.cap_stem, neck_top, 3),
        (arm_end_x - arm, CAP_HEIGHT, 7.8),
        (arm_end_x, CAP_HEIGHT, 7.8),
        (meet_x, meet_y, 3),
        (width, 0, 7.8),
        (width - leg, 0, 7.8),
        (w.cap_stem, neck_bottom, 3),
        (w.cap_stem, 0, w.cap_corner),
    ]), width


@glyph('A')
def A(w):
    """The bar lies low, so the closed counter gets enough white. The counter is flat at its tip and stays open."""
    width, foot = 82, 19.3
    middle = width / 2
    tip = middle - 1.7, .692 * CAP_HEIGHT
    bar_bottom, bar_top = .20 * CAP_HEIGHT, .20 * CAP_HEIGHT + 15.6

    def inner_edge(y):
        """x on the inner edge of the left stroke"""
        return x_on_line((foot, 0), tip, y)

    left = [
        (inner_edge(bar_bottom), bar_bottom, 3.6),
        (foot, 0, 8.4),
        (0, 0, 8.4),
        (middle - 7.8, CAP_HEIGHT, 8.4),
    ]
    counter = [
        (inner_edge(bar_top), bar_top, 4.4),
        (*tip, 3.7),
    ]
    return Outline([*left, *mirrored(left, width)]).cut([*counter, *mirrored(counter, width)], handle=HANDLE), width
