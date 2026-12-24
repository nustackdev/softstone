"""The small letters, in the order they are built.

1. The shoulder. n is a stem and the shared bend. Turned it is u, with a longer stem h, twice m.
2. The bowl. The same bend, closed against a stem: a d q, and in the mirror b p.
3. The rounds. o c e s have no stem and go a little over the lines.
4. The hook. A stem that runs out into an arm: l j t f r, and the tails of g and y.
5. The slants. v w x z k are straight strokes with the ends of a stem.

The forms at the end of parts 3 and 5 take sizes instead of a weight, because the capitals use them too.
"""
import math

from .measures import ASCENDER, DESCENDER, OVERSHOOT, X_HEIGHT
from .pen import Outline, flipped, glyph, mirrored, turned
from .pieces import arm_end, bowl, box, dot, open_round, ring, shared_bend, stem


# ---------- 1. the shoulder: n h u m
def arch(w):
    """The shape of n: the shared bend leaves the stem and comes down as a second one.

    The bend starts late, so the shoulder is full. The left side only stands: one wide bend against one firm side."""
    width = w.bowl_width
    outside, inside = shared_bend(w)
    return [
        (0, 0, w.corner),
        (0, X_HEIGHT, w.corner),
        (width, X_HEIGHT, outside),
        (width, 0, w.corner),
        (width - w.stem, 0, w.corner),
        (width - w.stem, X_HEIGHT - w.bar, flipped(inside)),
        (w.stem, X_HEIGHT - w.bar, w.inner_corner),
        (w.stem, 0, w.corner),
    ]


@glyph('n')
def n(w):
    return Outline(arch(w)), w.bowl_width


@glyph('h')
def h(w):
    return Outline(arch(w), stem(w, 0, ASCENDER)), w.bowl_width


@glyph('u')
def u(w):
    return Outline(arch(w)).turn(w.bowl_width, X_HEIGHT), w.bowl_width


@glyph('m')
def m(w):
    """Two arches, a little narrower and lighter than n, because three stems stand close together.

    Only the last arch has the full bend. The first one turns tighter inside, or a knot would sit on the middle leg."""
    leg = .97 * w.stem
    counter = .93 * (w.bowl_width - 2 * w.stem)
    middle = leg + counter  # the left side of the middle leg
    width = middle + leg + counter + leg
    outside, (across, along) = shared_bend(w)
    tight = w.at(.72, regular=.5, black=.72)  # in a light weight the larger bend would fill the joint
    first, last = (tight * across, tight * along), (.93 * across, along)
    return Outline([
        (0, 0, w.corner),
        (0, X_HEIGHT, w.corner),
        (width, X_HEIGHT, outside),
        (width, 0, w.corner),
        (width - leg, 0, w.corner),
        (width - leg, X_HEIGHT - w.bar, flipped(last)),
        (middle + leg, X_HEIGHT - w.bar, w.inner_corner),
        (middle + leg, 0, w.corner),
        (middle, 0, w.corner),
        (middle, X_HEIGHT - w.bar, flipped(first)),
        (leg, X_HEIGHT - w.bar, w.inner_corner),
        (leg, 0, w.corner),
    ]), width


# ---------- 2. the bowl: a d q b p
def small_bowl(w, side):
    """the bowl these letters share, with its bend on this side; its firm side is a stem as high as x"""
    return bowl(0, 0, w.bowl_width, X_HEIGHT, w.stem, w.bar, w.inner_corner, side, w.corner)


@glyph('a')
def a(w):
    """The bowl and nothing else. Its firm right side tells it from o."""
    return small_bowl(w, 'left'), w.bowl_width


@glyph('d')
def d(w):
    return Outline(stem(w, 0, ASCENDER, x=w.bowl_width - w.stem), small_bowl(w, 'left')), w.bowl_width


@glyph('q')
def q(w):
    return Outline(stem(w, DESCENDER, X_HEIGHT, x=w.bowl_width - w.stem), small_bowl(w, 'left')), w.bowl_width


@glyph('b')
def b(w):
    return Outline(stem(w, 0, ASCENDER), small_bowl(w, 'right')), w.bowl_width


@glyph('p')
def p(w):
    return Outline(stem(w, DESCENDER, X_HEIGHT), small_bowl(w, 'right')), w.bowl_width


# ---------- 3. the rounds: o c e s
@glyph('o')
def o(w):
    return ring(0, -OVERSHOOT, w.round_width, X_HEIGHT + OVERSHOOT, w.stem, w.bar), w.round_width


@glyph('c')
def c(w):
    width = .90 * w.width
    return Outline(open_round(width, -OVERSHOOT, X_HEIGHT + OVERSHOOT, w.stem, w.bar)), width


@glyph('e')
def e(w):
    """An o with a crossbar and an open mouth.

    Three level strokes share the height, so they are thinner. The mouth gets almost as much white as the eye: that
    keeps e readable when small. The foot stops short of the right side, so the letter does not close."""
    width = .97 * w.round_width
    bar, crossbar = w.tight_bar, .88 * w.tight_bar
    top, bottom = X_HEIGHT + OVERSHOOT, -OVERSHOOT
    height = top - bottom
    white = height - 2 * bar - crossbar
    mouth, eye = .46 * white, .54 * white
    under, over = bottom + bar + mouth, bottom + bar + mouth + crossbar  # the two edges of the crossbar
    outer, inner = arm_end(bar)
    small = .7 * w.inner_corner
    body = [
        (0, top, (.5 * height, .5 * width)),
        (width, top, (.5 * width, .46 * height)),
        (width, under, (1.1 * w.corner, .8 * w.corner)),
        (w.stem, under, small),
        (w.stem, bottom + bar, (.6 * mouth, .22 * width)),
        (width - 4, bottom + bar, inner),
        (width - 4, bottom, outer),
        (0, bottom, (.54 * width, .5 * height)),
    ]
    eye_bend = .86 * eye, width / 2 - w.stem
    return Outline(body).cut([
        (w.stem, over, small),
        (w.stem, top - bar, eye_bend),
        (width - w.stem, top - bar, flipped(eye_bend)),
        (width - w.stem, over, small),
    ]), width


def double_bend(width, height, stem, bar, *, lean, across, back, inset, lift):
    """The shape of s and S: an arm, a bend, the spine, the bend turned, an arm.

    The lower half is a little larger, or the letter seems to fall over. Three numbers do that: the upper arm stays
    back, the upper bend is inset, the spine lies above the middle by lift.
    lean: how much the spine falls to the right. across: how much of the width an outer bend takes."""
    top, bottom = height + OVERSHOOT, -OVERSHOOT
    half = .51 * bar * math.hypot(1, lean)  # half of the spine, measured upright

    def over(x):
        """the upper edge of the spine"""
        return height / 2 + lift + half + lean * (width / 2 - x)

    def under(x):
        """the lower edge of the spine"""
        return over(x) - 2 * half

    outer, inner = arm_end(bar)
    wide, narrow = across * width, .29 * width
    upper_outside = .55 * (top - under(inset))
    upper_inside = (top - bar - over(inset + stem)) / 2
    lower_outside = .55 * (over(width) - bottom)
    lower_inside = (under(width - stem) - bottom - bar) / 2
    return [
        # the upper arm, back along the inside of the upper bend, over the spine
        (inset, top, (upper_outside, .97 * wide)),
        (width - back, top, outer),
        (width - back, top - bar, inner),
        (inset + stem, top - bar, (narrow, upper_inside)),
        (inset + stem, over(inset + stem), (upper_inside, narrow)),
        (width, over(width), (wide, lower_outside)),
        # the same again from the other end
        (width, bottom, (lower_outside, wide)),
        (0, bottom, outer),
        (0, bottom + bar, inner),
        (width - stem, bottom + bar, (narrow, lower_inside)),
        (width - stem, under(width - stem), (lower_inside, narrow)),
        (inset, under(inset), (wide, upper_outside)),
    ]


@glyph('s')
def s(w):
    width, light = .97 * w.width, w.at(1, regular=1, black=.95)  # a heavy s gives some weight back to its two whites
    return Outline(double_bend(width, X_HEIGHT, light * .96 * w.stem, light * w.tight_bar,
                               lean=.09, across=.54, back=4.5, inset=1.4,
                               lift=w.at(1.1, regular=1.1, black=.4))), width


# ---------- 4. the hook: i l j t f r g y
FLOOR = DESCENDER - 3  # where the tails of j g y end: they are level, so they go a little deeper than the stem of p


def reach(w):
    """How far an arm or a tail runs past its stem. A light stem gives less width of its own, so the arm gives more."""
    return w.at(.32, regular=.375, black=.32) * w.width


def hook(w, height, run, stem, bar, inside=None):
    """A stem that turns right at its foot and runs on. Letters too narrow for the whole shared bend take this part.

    inside: the bend on the inside. It is what the stroke leaves of the outside one: larger in a light weight."""
    width = stem + run
    outside, _ = shared_bend(w)
    outer, inner = arm_end(bar)
    return [
        (0, 0, outside),
        (0, height, w.corner),
        (stem, height, w.corner),
        (stem, bar, inside or (w.at(14, regular=17, black=11), w.at(13, regular=16, black=11.4))),
        (width, bar, inner),
        (width, 0, outer),
    ]


def hang(points, right):
    """a hook in the mirror, hung below the line: its stem ends at right and at the x-height, its foot turns left"""
    return Outline(points).mirror(right).shift(0, FLOOR)


def spot(w):
    """The dot of i and j, a little wider than the stem, in Black as wide. High enough to stay apart in small sizes,
    but never higher than a round form as tall as the ascender."""
    half = w.at(.53, regular=.56, black=.5) * w.stem
    return dot(w.stem / 2 - half, X_HEIGHT + w.at(11.5, regular=12.5, black=8.5), half)


@glyph('i')
def i(w):
    return Outline(stem(w, 0, X_HEIGHT), spot(w)), w.stem


@glyph('l')
def l(w):
    """The foot tells it from I and 1. It is a little shorter than the others: then the stems of ll stand as far apart
    as those of n."""
    run = reach(w) - 3.2
    return Outline(hook(w, ASCENDER, run, w.stem, w.bar)), w.stem + run


@glyph('j')
def j(w):
    """The width is only the stem, the tail hangs out to the left under the letter before it."""
    return hang(hook(w, X_HEIGHT - FLOOR, reach(w), w.stem, w.bar), w.stem).add(spot(w)), w.stem


def light_hook(w, height):
    """the body of t and f. Stem and crossbar are a touch lighter, so the crossing does not clot"""
    return Outline(hook(w, height, reach(w), .95 * w.stem, w.bar))


def crossed(w, body):
    """a light hook with its crossbar, which hangs from the x-height and stands out a little on the left"""
    left, right = w.at(-.13, regular=-.13, black=-.15) * w.width, .95 * w.stem + reach(w)
    body.add(box(left, X_HEIGHT - .84 * w.stem, right - 1, X_HEIGHT, w.at(7.29, regular=4.94, black=8.4)))
    return body.shift(-left), right - left


@glyph('t')
def t(w):
    return crossed(w, light_hook(w, 92))


@glyph('f')
def f(w):
    """t upside down and taller."""
    return crossed(w, light_hook(w, ASCENDER).flip(ASCENDER))


@glyph('r')
def r(w):
    """An arm, not half an n: it ends flat, so r stays open next to round letters."""
    width = w.stem + reach(w)
    outer, inner = arm_end(w.bar)
    return Outline([
        (0, 0, w.corner),
        (0, X_HEIGHT, w.corner),
        (width, X_HEIGHT, outer),
        (width, X_HEIGHT - w.bar, inner),
        (w.stem, X_HEIGHT - w.bar, w.inner_corner),
        (w.stem, 0, w.corner),
    ]), width


def long_tail(w):
    """The tail of g and y: it runs back under the whole letter, and is lighter because it is long. A heavy one is
    lighter still, so there is white between it and the letter."""
    bar = w.at(.8, regular=.83, black=.7) * w.stem
    run = w.bowl_width - w.stem - 5
    foot, *rest = hook(w, X_HEIGHT - FLOOR, run, w.stem, bar,
                        inside=(w.at(15, regular=18, black=12), w.at(24, regular=28, black=20)))
    # The foot goes last: the pen drops the crumb of an edge between arm and foot, but not where a shape closes.
    return hang([*rest, foot], w.bowl_width)


@glyph('g')
def g(w):
    """The bowl of a, a little higher and lighter below, so there is white between bowl and tail."""
    bottom = .12 * w.stem
    body = bowl(0, bottom, w.bowl_width, X_HEIGHT, w.stem, .95 * w.bar, w.inner_corner, 'left', w.corner)
    return body.add(long_tail(w)), w.bowl_width


@glyph('y')
def y(w):
    """u with the tail of g."""
    body, width = u(w)
    return body.add(long_tail(w)), width


# ---------- 5. the slants: v w x z k
# Slanted strokes weigh about 90% of a stem. Where two of them meet, the white goes deep into the corner, so no black
# spot forms. The numbers were found by eye for Bold.
def level_cut(thickness, dx, dy):
    """how wide a slanted stroke is when it is cut level, not square; the stroke moves dx across while it goes dy up"""
    return thickness * math.hypot(1, dx / dy)


def vee(width, height, top, foot, notch, corners):
    """The shape of v and V.

    top, foot: how wide the ends are. notch: the white corner between the strokes as (width, height, corner); it is
    a little flat, so it stays open. corners: at the top and at the foot."""
    middle = width / 2
    gap, notch_y, notch_corner = notch
    top_corner, foot_corner = corners
    arm = [
        (0, height, top_corner),
        (top, height, top_corner),
        (middle - gap / 2, notch_y, notch_corner),
    ]
    return [
        *arm,
        *mirrored(arm, width),
        (middle + foot / 2, 0, foot_corner),
        (middle - foot / 2, 0, foot_corner),
    ]


def double_vee(width, height, top, foot, gap, notch_y, peak_y, corners):
    """The shape of w and W: four strokes of one weight, the middle peak as high as the arms.

    top: how wide the outer ends are. foot: the same for both feet and the middle peak. gap: how wide the white corners
    are cut flat; the upper ones lie at notch_y, the lower one at peak_y. corners: outer ends, feet, white corners."""
    middle = width / 2
    foot_x = (middle + top) / 2 - foot / 4
    top_corner, foot_corner, notch_corner = corners
    left = [
        (0, height, top_corner),
        (top, height, top_corner),
        (foot_x - gap / 2, notch_y, notch_corner),
        (foot_x + gap / 2, notch_y, notch_corner),
        (middle - foot / 2, height, foot_corner),
    ]
    under = [
        (middle - gap / 2, peak_y, notch_corner),
        (foot_x + foot / 2, 0, foot_corner),
        (foot_x - foot / 2, 0, foot_corner),
    ]
    return [*left, *mirrored(left, width), *mirrored(under, width), *under]


def cross(width, height, thickness, corner, narrow=.045):
    """The shape of x and X: two straight strokes, the upper half a little narrower, or it would look the larger one."""
    # The level cut depends on the slope and the slope on the level cut. A few rounds settle both.
    cut = thickness
    for _ in range(30):
        cut = level_cut(thickness, width - cut, height)
    middle, run = width / 2, width - cut
    upper = [
        (0, height, corner),
        (cut, height, corner),
        (middle, height * middle / run - 1.6, corner / 2),
        (width - cut, height, corner),
        (width, height, corner),
        (width - run / 2, height / 2, corner / 2),
    ]
    return [(middle + (x - middle) * (1 - narrow * y / height), y, size)
            for x, y, size in upper + turned(upper, width, height)]


def zed(width, height, bar, slant, indent, corners):
    """The shape of z and Z.

    slant: where the slanted stroke leaves the foot. indent: how much later the top starts and how much earlier it ends
    than the foot, so the letter stands. corners: arm ends, the two outer turns, the two inner ones."""
    start, stop = indent[0], width - indent[1]
    end_corner, turn_corner, inner_corner = corners
    return [
        # the top, down the slant, and the foot
        (start, height, end_corner),
        (stop, height, turn_corner),
        (stop, height - bar - 1, turn_corner),
        (slant, bar, inner_corner),
        (width, bar, end_corner),
        # back along the foot and up the slant
        (width, 0, end_corner),
        (0, 0, turn_corner),
        (0, bar + 1, turn_corner),
        (stop - slant, height - bar, inner_corner),
        (start, height - bar, end_corner),
    ]


@glyph('v')
def v(w):
    width = w.at(68.5, regular=63, black=76)
    notch = w.at(2.2, regular=2, black=2.4), w.at(28.4, regular=18.5, black=35.6), w.by_inner_corner(3.7)
    return Outline(vee(width, X_HEIGHT, top=w.at(18, regular=12.4, black=23.5), foot=w.at(14.8, regular=10.8, black=19),
                       notch=notch, corners=(w.by_stem(8), w.by_stem(6.6)))), width


@glyph('w')
def w(w):
    """Four strokes stand close together, so in a heavy weight they are lighter than those of v."""
    width = w.at(112.5, regular=105, black=126)
    return Outline(double_vee(width, X_HEIGHT, top=w.at(17.5, regular=12, black=22.5),
                              foot=w.at(16.2, regular=11.3, black=20.5), gap=w.at(1.8, regular=1.7, black=2),
                              notch_y=w.at(28.5, regular=20.1, black=33.6), peak_y=w.at(43, regular=51.2, black=38),
                              corners=(w.by_stem(7.4), w.by_stem(6.2), w.by_inner_corner(3.4)))), width


@glyph('x')
def x(w):
    width = w.at(68.5, regular=62, black=77.5)
    return Outline(cross(width, X_HEIGHT, w.at(18.4, regular=12.3, black=22), w.by_stem(7.4))), width


@glyph('z')
def z(w):
    width = w.at(59, regular=53.5, black=66)
    return Outline(zed(width, X_HEIGHT, w.by_bar(15.8), slant=w.at(21.8, regular=14.1, black=29.4), indent=(3.4, 2.6),
                       corners=(w.by_stem(6.6), w.by_stem(9), w.by_inner_corner(3.7)))), width


@glyph('k')
def k(w):
    """Arm and leg meet away from the stem and reach it through one short root. So both keep their weight up to the
    end, and no knot sits on the stem."""
    # the leg steps out further than the arm
    width, arm_end_x = w.at(66.5, regular=60.5, black=76), w.at(61.5, regular=55, black=70.5)
    meet_x, meet_y = w.at(36, regular=25, black=45.8), 40
    light = w.at(1, regular=1, black=.92)  # a heavy arm and leg give some weight back, so the white beside them stays
    root = w.at(7, regular=5.6, black=8.8)  # half of its thickness
    root_top, root_bottom = meet_y + root, meet_y - root
    end, joint, root_corner = w.by_stem(7), w.by_inner_corner(3.2), w.by_inner_corner(2.4)

    # How far arm and leg move across for one step up, and how wide they are when cut level.
    arm_slope = (arm_end_x - meet_x) / (X_HEIGHT - meet_y)
    leg_slope = (width - meet_x) / meet_y
    arm = level_cut(light * w.by_stem(16.4), arm_slope, 1)
    leg = level_cut(light * w.by_stem(17.8), leg_slope, 1)

    # Where the left edges of arm and leg run into the root. In a heavy weight that place lies inside the stem: then
    # the edge runs straight into the stem.
    arm_x = meet_x - arm + (root_top - meet_y) * arm_slope
    leg_x = width - leg - root_bottom * leg_slope
    if arm_x > w.stem + 1.5:
        over = [(w.stem, root_top, joint), (arm_x, root_top, root_corner)]
    else:
        over = [(w.stem, meet_y + (w.stem - meet_x + arm) / arm_slope, joint)]
    if leg_x > w.stem + 1.5:
        under = [(leg_x, root_bottom, root_corner), (w.stem, root_bottom, joint)]
    else:
        under = [(w.stem, (width - leg - w.stem) / leg_slope, joint)]

    return Outline([
        (0, 0, w.corner),
        (0, ASCENDER, w.corner),
        (w.stem, ASCENDER, w.corner),
        *over,
        (arm_end_x - arm, X_HEIGHT, end),
        (arm_end_x, X_HEIGHT, end),
        (meet_x, meet_y, w.by_inner_corner(4)),
        (width, 0, end),
        (width - leg, 0, end),
        *under,
        (w.stem, 0, w.corner),
    ]), width
