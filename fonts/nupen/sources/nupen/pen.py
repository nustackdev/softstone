"""The pen: the curve, the corners, the outline a glyph is drawn in, and the register of all glyphs.

A shape is a list of points (x, y, corner), clockwise. The points are the raw corners of the form, as if cut from paper;
the corner says how it turns there:

    7                 a small round corner. 7 is its size at a right angle; a sharp corner reaches further
    0                 a raw corner, for places that end up inside another stroke
    (39, 36)          a bend: how far before the corner it starts and how far after the corner it ends
    (39, 36, .7)      the same with its own handle
    ArmCorner(16.2)   the outer corner of an arm, see there

The middle line of a stroke has bends too, and there they may be negative: see stroke() in pieces.py.
"""
import math
from dataclasses import dataclass

import pathops

# ---------- the curve
# Every bend is a quarter of |x|^3 + |y|^3 = 1, stretched. It stays straight longer than a circle and then turns, which
# gives the full shoulders. A font holds cubic curves, not this one, so a quarter is one cubic whose two handles go this
# share of the way to the corner. The middle of the true quarter lies at .7937 on both axes. The middle of a cubic with
# handle h lies at (4 + 3h) / 8, so h is about .783.
HANDLE = .7833
COUNTER_HANDLE = .80  # white shapes: a touch fuller, so their corners do not clog


# ---------- corners
@dataclass(frozen=True)
class ArmCorner:
    """The outer corner at the end of an arm (c, s, r, t): long on the level side, short on the upright one.

    The arm already starts to turn before it ends, so it looks like a cut piece of a bend and not like a plank."""

    bar: float  # how thick the arm is
    LEVEL, UPRIGHT = 1.30, .68

    def reach(self, corner, neighbour):
        """how far the curve runs from the corner towards this neighbour"""
        level = abs(neighbour[1] - corner[1]) < .5
        return (self.LEVEL if level else self.UPRIGHT) * self.bar


def flipped(corner):
    """the same corner walked the other way round. Only a bend changes: before and after swap"""
    return (corner[1], corner[0], *corner[2:]) if isinstance(corner, tuple) else corner


def _turn(before, point, after, handle):
    """a corner in its full form: [reach before, reach after, handle]"""
    x, y, corner = point
    if isinstance(corner, ArmCorner):
        return [corner.reach(point, before), corner.reach(point, after), handle]
    if isinstance(corner, tuple):
        return [corner[0], corner[1], corner[2] if len(corner) > 2 else handle]
    (ax, ay), (bx, by) = [(q[0] - x, q[1] - y) for q in (before, after)]
    # 0 at a right angle, towards 1 in a sharp corner, towards -1 in a blunt one
    sharp = max((ax * bx + ay * by) / math.hypot(ax, ay) / math.hypot(bx, by), -1)
    reach = corner * ((1 + sharp) / (1 - sharp)) ** .3
    return [reach, reach, handle - .2 * max(sharp, 0)]


# ---------- moving points
def mirrored(points, width):
    """the points seen in a mirror, within 0 and width. They stay clockwise, so they can continue the same shape"""
    return [(width - x, y, flipped(corner)) for x, y, corner in points[::-1]]


def turned(points, width, height):
    """the points turned upside down, within width and height"""
    return [(width - x, height - y, corner) for x, y, corner in points]


def x_on_line(p, q, y):
    """x at height y on the line through p and q"""
    return p[0] + (q[0] - p[0]) * (y - p[1]) / (q[1] - p[1])


# ---------- the outline
class Outline:
    """The outline of a glyph while it is drawn: shapes are added and cut, the result is always one clean form.

    A shape is a list of points, another Outline, or a pathops.Path for the rare curve that is no quarter.
    Every operation changes the outline and returns it, so they can be chained."""

    def __init__(self, *shapes):
        self.path = pathops.Path()
        self.add(*shapes)

    def add(self, *shapes, handle=HANDLE):
        return self._combine(pathops.PathOp.UNION, shapes, handle)

    def cut(self, *shapes, handle=COUNTER_HANDLE):
        return self._combine(pathops.PathOp.DIFFERENCE, shapes, handle)

    def _combine(self, operation, shapes, handle):
        for shape in shapes:
            path = shape if isinstance(shape, pathops.Path) else \
                shape.path if isinstance(shape, Outline) else _path(shape, handle)
            self.path = pathops.op(self.path, path, operation)
        return self

    @property
    def bounds(self):
        """left, bottom, right, top"""
        return self.path.bounds

    # Moving the whole outline.
    def _transform(self, *matrix):
        self.path = self.path.transform(*matrix)
        return self

    def shift(self, dx, dy=0):
        return self._transform(1, 0, 0, 1, dx, dy)

    def mirror(self, width):
        """left and right swap, within 0 and width"""
        return self._transform(-1, 0, 0, 1, width, 0)

    def flip(self, height):
        """top and bottom swap, within 0 and height"""
        return self._transform(1, 0, 0, -1, 0, height)

    def turn(self, width, height):
        """upside down, as n becomes u"""
        return self._transform(-1, 0, 0, -1, width, height)

    def rotate(self, degrees):
        """around (0, 0), against the clock"""
        c, s = math.cos(math.radians(degrees)), math.sin(math.radians(degrees))
        return self._transform(c, s, -s, c, 0, 0)

    def weld(self, size, *places):
        """A small round corner where two strokes meet: the one n has between arch and stem.

        Adding shapes leaves raw inner corners. For every place (x, y) the nearest corner of the outline is filled. The
        filling starts size before the corner on both sides, in the direction the outline has there, so it flows out of
        a bowl without a break. Add everything first, weld last."""
        for place in places:
            points, corner = _nearest_corner(self.path, place)
            tip = points[corner]
            start, u = _walk(points, corner, -1, size)
            end, v = _walk(points, corner, 1, size)
            # where the two directions meet: so far from start along u, and from end along v
            cross = u[0] * v[1] - u[1] * v[0]
            dx, dy = end[0] - start[0], end[1] - start[1]
            from_start, from_end = (dx * v[1] - dy * v[0]) / cross, (dx * u[1] - dy * u[0]) / cross
            if from_start <= 0 or from_end <= 0:
                raise ValueError(f'no weld of {size} at {place}: the outline turns away before it. Take another size')
            behind = tuple(tip[k] * 2 - (start[k] + end[k]) / 2 for k in (0, 1))  # inside the black, so no gap stays
            filling = pathops.Path()
            pen = filling.getPen()
            pen.moveTo(start)
            pen.curveTo(tuple(start[k] + u[k] * from_start * .6 for k in (0, 1)),
                        tuple(end[k] + v[k] * from_end * .6 for k in (0, 1)), end)
            pen.lineTo(behind)
            pen.closePath()
            self.add(filling)
        return self


def _path(points, handle):
    """a closed path through the points, with their corners turned"""
    count = len(points)
    turns = [_turn(points[i - 1], points[i], points[(i + 1) % count], handle) for i in range(count)]
    # Two corners never want more than the edge between them.
    for i in range(count):
        j = (i + 1) % count
        edge, wanted = math.dist(points[i][:2], points[j][:2]), turns[i][1] + turns[j][0]
        if wanted > edge:
            turns[i][1] *= edge / wanted
            turns[j][0] *= edge / wanted
    path = pathops.Path()
    pen = path.getPen()
    last = None
    for i, (point, (before, after, handle)) in enumerate(zip(points, turns)):
        previous, following = points[i - 1], points[(i + 1) % count]
        start, end = _towards(point, previous, before), _towards(point, following, after)
        if last is None:
            pen.moveTo(start)
        elif math.dist(start, last) > .6:  # no crumbs: a shorter edge is left out, one bend runs into the next
            pen.lineTo(start)
        if before or after:
            pen.curveTo(_towards(point, previous, before * (1 - handle)),
                        _towards(point, following, after * (1 - handle)), end)
        last = end
    pen.closePath()
    return path


def _towards(p, q, distance):
    """the point so far from p on the way to q"""
    length = math.dist(p[:2], q[:2])
    return p[0] + (q[0] - p[0]) / length * distance, p[1] + (q[1] - p[1]) / length * distance


def _nearest_corner(path, place, steps=96):
    """the contour whose corner is nearest to the place, as many short lines, and the index of that corner in it"""
    found = []
    for contour in path.contours:
        points, corners = [], []
        for kind, args in contour.segments:
            if kind in ('moveTo', 'lineTo'):
                points.append(args[0])
            elif kind == 'curveTo':
                a, b, c, d = points[-1], *args
                for t in (j / steps for j in range(1, steps + 1)):
                    m = 1 - t
                    points.append(tuple(m ** 3 * a[k] + 3 * t * m ** 2 * b[k] + 3 * t * t * m * c[k] + t ** 3 * d[k]
                                        for k in (0, 1)))
            corners.append(len(points) - 1)
        found += [(math.dist(points[i], place), points, i) for i in corners]
    _, points, corner = min(found, key=lambda f: f[0])
    return points, corner


def _walk(points, corner, step, distance):
    """the point on the outline so far from the corner, and the direction there, back towards the corner"""
    tip, i = points[corner], corner
    while math.dist(points[i % len(points)], tip) < distance:
        i += step
    far, near = points[i % len(points)], points[(i - step) % len(points)]
    share = (distance - math.dist(near, tip)) / (math.dist(far, tip) - math.dist(near, tip))
    length = math.dist(far, near)
    return (tuple(near[k] + (far[k] - near[k]) * share for k in (0, 1)),
            tuple((near[k] - far[k]) / length for k in (0, 1)))


# ---------- the register
GLYPHS = {}  # character: function(weight) that returns (outline, width)


def glyph(*characters):
    """Registers the function below it as the drawing of these characters.

    The function takes a Weight and returns the outline and its width. The outline stands on x = 0; the white on both
    sides is not its business, it comes from SIDES. The function itself stays usable: ₿ starts from B(w)."""
    def register(draw):
        for character in characters:
            if character in GLYPHS:
                raise ValueError(f'{character} is drawn twice: {GLYPHS[character].__module__} and {draw.__module__}')
            GLYPHS[character] = draw
        return draw
    return register
