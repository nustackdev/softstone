"""The pieces every glyph is built from. One form used again and again is what makes the letters a family.

Pieces that are one shape return a list of points, to be added or cut. Pieces with a counter return an Outline.
Boxes are given as left, bottom, right, top."""
import math

from .measures import X_HEIGHT
from .pen import ArmCorner, Outline, flipped


# ---------- straight
def box(left, bottom, right, top, corner):
    """corner: one for all four, or a list: top left, top right, bottom right, bottom left"""
    top_left, top_right, bottom_right, bottom_left = corner if isinstance(corner, list) else [corner] * 4
    return [(left, top, top_left), (right, top, top_right), (right, bottom, bottom_right), (left, bottom, bottom_left)]


def stem(w, bottom, top, x=0):
    """the upright stroke of the small letters, its left side at x"""
    return box(x, bottom, x + w.stem, top, w.corner)


def dot(x, y, half):
    """the dot of i and of every sign: four quarters of the curve. Its lower left corner is at (x, y)"""
    corner = half, half
    return [(x, y, corner), (x, y + 2 * half, corner), (x + 2 * half, y + 2 * half, corner), (x + 2 * half, y, corner)]


def arm_end(bar):
    """the two corners at the end of an arm, as in c and s: the outer one already turns, the inner one is small"""
    return ArmCorner(bar), .32 * bar


# ---------- bends
def bend(width, height, stem, bar, inner_corner):
    """The one bend, as (across, along) for its outside and its inside.

    It takes 62% of the width and half of the height. The inside is smaller by a little more than the stem, so the
    stroke keeps its weight all the way round. The bend turns wide on one side, the other side stands: that is the voice
    of the face."""
    outside = .62 * width, height / 2
    inside = min(width - 2 * stem - inner_corner, outside[0] - 1.24 * stem), (height - 2 * bar) / 2
    return outside, inside


def shared_bend(w):
    """the bend in its size for the small letters: the same in a b d p q g and in n h m u y"""
    return bend(w.bowl_width, X_HEIGHT, w.stem, w.bar, w.inner_corner)


def bowl(left, bottom, right, top, stem, bar, inner_corner, side, corner=None, foot=1):
    """A closed bowl: the wide bend on one side ('left' as in a, 'right' as in b), tight against a stem on the other.

    corner: the corners on the stem side. None if the stem is a stroke of its own, as in the capitals: then the bowl
    starts inside it.
    foot: how much of its width the lower outside bend takes, for a stroke that leaves the bowl there."""
    outside, inside = bend(right - left, top - bottom, stem, bar, inner_corner)
    start = 0 if corner is not None else .6 * stem
    lower = foot * outside[0], outside[1]
    corner = corner or 0
    if side == 'right':
        black = [(left + start, bottom, corner), (left + start, top, corner),
                 (right, top, outside), (right, bottom, flipped(lower))]
        white = [(left + stem, bottom + bar, inner_corner), (left + stem, top - bar, inner_corner),
                 (right - stem, top - bar, inside), (right - stem, bottom + bar, flipped(inside))]
    else:
        black = [(left, bottom, lower), (left, top, flipped(outside)),
                 (right - start, top, corner), (right - start, bottom, corner)]
        white = [(left + stem, bottom + bar, inside), (left + stem, top - bar, flipped(inside)),
                 (right - stem, top - bar, inner_corner), (right - stem, bottom + bar, inner_corner)]
    return Outline(black).cut(white)


def ring(left, bottom, right, top, stem, bar):
    """a closed round: o O and the rounds of %"""
    def quarters(left, bottom, right, top):
        half = (right - left) / 2, (top - bottom) / 2
        return [(left, bottom, half), (left, top, flipped(half)), (right, top, half), (right, bottom, flipped(half))]
    return Outline(quarters(left, bottom, right, top)).cut(quarters(left + stem, bottom + bar, right - stem, top - bar))


def open_round(width, bottom, top, stem, bar):
    """c and C: round on the left, two flat arms on the right that leave the mouth clearly open"""
    height, across = top - bottom, .56 * width
    outside, inside = (across, height / 2), (max(across - 1.05 * stem, 4), height / 2 - bar)
    outer, inner = arm_end(bar)
    return [(0, top, flipped(outside)), (width, top, outer), (width, top - bar, inner), (stem, top - bar, inside),
            (stem, bottom + bar, flipped(inside)), (width, bottom + bar, inner), (width, bottom, outer),
            (0, bottom, outside)]


# ---------- a stroke along a line
def stroke(line, thickness, start=(7, 7), end=(7, 7), level_ends=False):
    """A stroke along its middle line.

    line: points (x, y, bend), the corners of the middle line. The bend is a number or (before, after), measured on the
    middle; both sides are worked out from it, so the stroke keeps its weight through the turn. 0 rounds the outer side
    of a point by what the thickness adds there; a negative bend makes this tip tighter, as in the arrow and in <.
    thickness: one number for every piece of the line.
    start, end: the corners at both ends, as (left, right) of the walk.
    level_ends: cut both ends level like the foot of v, not square to the stroke."""
    count = len(line)
    directions = []
    for p, q in zip(line, line[1:]):
        length = math.dist(p[:2], q[:2])
        directions.append(((q[0] - p[0]) / length, (q[1] - p[1]) / length))

    def side(sign):
        """the points of one side: 1 is left of the walk, -1 is right"""
        points = []
        for i, (x, y, corner) in enumerate(line):
            here, there = max(i - 1, 0), min(i, count - 2)  # the pieces before and after this point
            a, b = directions[here], directions[there]
            half, next_half = sign * thickness[here] / 2, sign * thickness[there] / 2
            dx, dy = -a[1] * half, a[0] * half
            if i in (0, count - 1):
                if level_ends:
                    dx, dy = dx - a[0] * dy / a[1], 0
                points.append((x + dx, y + dy, (end if i else start)[sign < 0]))
                continue
            # The corner of this side lies where the two shifted lines meet.
            cosine, sine = a[0] * b[0] + a[1] * b[1], a[0] * b[1] - a[1] * b[0]
            along = (half * cosine - next_half) / sine if abs(sine) > 1e-6 else 0
            dx, dy = dx + a[0] * along, dy + a[1] * along
            before, after = corner if isinstance(corner, tuple) else (corner, corner)
            # The bend is measured on the middle line, so each side adds or drops what it is longer or shorter.
            reach = max(before + dx * a[0] + dy * a[1], 3), max(after - dx * b[0] - dy * b[1], 3)
            points.append((x + dx, y + dy, reach))
        return points

    return side(1) + [(x, y, flipped(corner)) for x, y, corner in side(-1)[::-1]]
