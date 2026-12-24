"""The pen: points, bends and closed forms.

Our curve is |x|^3 + |y|^3 = r^3, the bend of nupen and nubend, stretched or laid into a slant. It is what every point
with a bend draws. Where it fights the thing, `arc`, `wheel` and `ellipse` draw a natural curve: a true arc. There is no
third kind and no handle by hand.

A point is (x, y) or (x, y, bend). The bend is how far before and after the corner the edge starts to turn; a pair
(before, after) stretches it. The box is 24 x 24, y runs down, closed forms run clockwise."""
import math
from dataclasses import dataclass, replace
from functools import cache

import pathops
from fontTools.misc.bezierTools import calcCubicArcLength, splitCubicAtT
from fontTools.pens.recordingPen import RecordingPen

LINE = 2.0      # every line
SIGN = 2.8      # the lines of a sign in the filled set: nothing in a plus or an arrow can fill
GAP = 2.0       # white between two parts that stand apart
OVER = 1.6      # white around a part that lies on top of another
FIRM = 2.7      # the firm corner of a body
BIG = 7.0       # the big bend of a body
END = .85       # the corner of a flat end
INSIDE = .7     # the least corner of the white inside a body
HANDLE = .7832  # one cubic with this handle runs through the middle of |x|^3 + |y|^3 = 1
REACH = (3 * HANDLE + 4) / 8 * math.sqrt(2)  # how far a round form reaches on its diagonal, of its half width
TOUCH = .02     # two arcs whose ends lie closer than this meet
CIRCLES = []    # every bend of a true arc, kept apart: the check asks the file of the icon why it is there
DRAWN = []      # every bend drawn since the list was last cleared: the check compares an icon with it


# ---- geometry

def pair(r):
    """a bend as (before, after)"""
    return tuple(r) if isinstance(r, (tuple, list)) else (r, r)


def unit(a, b):
    """the direction from a to b, one long"""
    d = math.dist(a[:2], b[:2])
    return (b[0] - a[0]) / d, (b[1] - a[1]) / d


def toward(p, q, t):
    """the point at share t of the way from p to q"""
    return p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t


def _corner(p):
    if len(p) > 3:
        raise ValueError(f'a point is x, y, bend. There is one curve and no other handle: {p}')
    return (p[0], p[1], p[2] if len(p) > 2 else 0)


def _shift(c, a, b, g, least):
    """corner c between directions a and b, moved out by g. Its bend changes, so it stays g away in the middle too"""
    cross, dot = a[0] * b[1] - a[1] * b[0], a[0] * b[0] + a[1] * b[1]
    t = cross / (1 + dot)
    half = math.acos(max(-1, min(1, -dot))) / 2
    middle = 1 - (3 * HANDLE + 4) / 8
    more = g * (1 / math.sin(half) - 1) / (2 * middle * math.cos(half)) if math.cos(half) > 1e-6 else 0
    more = more if cross > 0 else -more
    return [c[0] + a[1] * g + a[0] * g * t, c[1] - a[0] * g + a[1] * g * t, [max(least, q + more) for q in pair(c[2])]]


def _fit(corners, closed=True):
    """two bends that want the same piece of an edge share it"""
    n = len(corners)
    for i in range(n if closed else n - 1):
        c, e = corners[i], corners[(i + 1) % n]
        k = min(1, math.dist(c[:2], e[:2]) / max(1e-6, c[2][1] + e[2][0]))
        c[2][1] *= k
        e[2][0] *= k
    return corners


def grow(corners, g, least=INSIDE):
    """the same form, g wider all round; g below 0 makes it narrower"""
    if _round(corners):
        return _aside(corners, g, least)
    c, n = [_corner(p) for p in corners], len(corners)
    out = [_shift(c[i], unit(c[i - 1], c[i]), unit(c[i], c[(i + 1) % n]), g, least) for i in range(n)]
    for i in range(n):          # where two bends met, they meet again: the inside of a round form is round too
        k, a, b = (i + 1) % n, c[i], c[(i + 1) % n]
        if pair(a[2])[1] + pair(b[2])[0] > .97 * math.dist(a[:2], b[:2]):
            wide = math.dist(out[i][:2], out[k][:2]) / max(1e-6, out[i][2][1] + out[k][2][0])
            if wide > 1:
                out[i][2][1] *= wide
                out[k][2][0] *= wide
    return _fit(out)


def outline(corners):
    """corners to a closed path"""
    if _round(corners):
        return _outline_with_arcs(corners)
    corners = [_corner(p) for p in corners]
    n = len(corners)
    for i, c in enumerate(corners):
        e = corners[(i + 1) % n]
        need, room = pair(c[2])[1] + pair(e[2])[0], math.dist(c[:2], e[:2])
        if need > room * 1.12 + .02:
            places = f'({c[0]:.1f}, {c[1]:.1f}) and ({e[0]:.1f}, {e[1]:.1f})'
            raise ValueError(f'the bends at {places} need {need:.1f}, the edge is {room:.1f}')
    corners = _fit([[c[0], c[1], list(pair(c[2]))] for c in corners])
    path = pathops.Path()
    pen = path.getPen()
    for i, c in enumerate(corners):
        a, b, k = unit(c, corners[i - 1]), unit(c, corners[(i + 1) % n]), HANDLE
        ra, rb = c[2]
        start, handle, other_handle, end = (
            (c[0] + u[0] * far, c[1] + u[1] * far)
            for u, far in ((a, ra), (a, ra * (1 - k)), (b, rb * (1 - k)), (b, rb)))
        (pen.lineTo if i else pen.moveTo)(start)
        if ra or rb:
            bend = start, handle, other_handle, end
            pen.curveTo(*bend[1:])
            DRAWN.append(bend)
    pen.closePath()
    return path


def true_circle(x, y, r):
    """a circle as a finished path, for `disc`. In points it is `wheel`"""
    path = pathops.Path()
    pen = path.getPen()
    k = r * 4 / 3 * (math.sqrt(2) - 1)      # the handles that come closest to a circle
    pen.moveTo((x, y - r))
    for a, b in ((0, -1), (1, 0), (0, 1), (-1, 0)):     # where a quarter starts: above, right, below, left
        start, end = (x + a * r, y + b * r), (x - b * r, y + a * r)
        bend = start, (start[0] - b * k, start[1] + a * k), (end[0] + a * k, end[1] + b * k), end
        pen.curveTo(*bend[1:])
        CIRCLES.append(bend)
    pen.closePath()
    return path


def stroke(points, w, longer=(0, 0), end=None):
    """a line along its middle, w thick, with flat ends"""
    if _round(points):
        return _stroke_with_arcs(points, w, longer, w * .425 if end is None else end)
    p = [_corner(q) for q in points]
    end = w * .425 if end is None else end
    for i, j, by in ((0, 1, longer[0]), (-1, -2, longer[1])):
        if by:
            u = unit(p[j], p[i])
            p[i] = (p[i][0] + u[0] * by, p[i][1] + u[1] * by, *p[i][2:])
    sides = []
    for s in (1, -1):
        side = []
        for i, c in enumerate(p):
            a = unit(p[max(0, i - 1)], p[max(0, i - 1) + 1])
            b = unit(c, p[i + 1]) if i < len(p) - 1 else a
            side.append(_shift(c, a, b, s * w / 2, .45))
        side[0][2], side[-1][2] = [end, end], [end, end]
        sides.append(_fit(side, False))
    back = [[x, y, r[::-1]] for x, y, r in reversed(sides[1])]
    return outline(sides[0] + back)


def box(l, t, r, b, tl=FIRM, tr=None, br=None, bl=None):
    """four corners: left, top, right, bottom, then the bends from upper left on, clockwise"""
    tr, br, bl = (tl if c is None else c for c in (tr, br, bl))
    return [(l, t, tl), (r, t, tr), (r, b, br), (l, b, bl)]


def round_form(x, y, h, v=None):
    """a round form: four bends and nothing between them, like the o of nupen. h and v are half its width and height"""
    v = v or h
    return [(x - h, y - v, (v, h)), (x + h, y - v, (h, v)), (x + h, y + v, (v, h)), (x - h, y + v, (h, v))]


def turn(points, degrees, x=12, y=12):
    """the same points, turned clockwise around x, y"""
    if _round(points):
        return [p.turned(degrees, x, y) if isinstance(p, Arc) else turn([p], degrees, x, y)[0] for p in points]
    c, s = math.cos(math.radians(degrees)), math.sin(math.radians(degrees))
    return [(x + (p[0] - x) * c - (p[1] - y) * s, y + (p[0] - x) * s + (p[1] - y) * c, *p[2:]) for p in points]


def move(points, x, y):
    """the same points, x to the right and y down"""
    if _round(points):
        return [p.moved(x, y) if isinstance(p, Arc) else move([p], x, y)[0] for p in points]
    return [(p[0] + x, p[1] + y, *p[2:]) for p in points]


def mirror(half, x=12):
    """the left half of a body, clockwise from the bottom to the top, and its mirror image"""
    other = [(2 * x - c[0], c[1], pair(c[2])[::-1] if len(c) > 2 else 0) for c in half if abs(c[0] - x) > 1e-6]
    return half + other[::-1]


def blunt(corners, i, back, r=1):
    """a narrow point gets a flat end: cut back along both edges, then softened"""
    c, n = corners[i], len(corners)
    a, b = ((c[0] + u[0] * back, c[1] + u[1] * back) for u in (unit(c, corners[i - 1]), unit(c, corners[(i + 1) % n])))
    flat = min(r, math.dist(a, b) * .46)
    return [*corners[:i], (*a, (r, flat)), (*b, (flat, r)), *corners[i + 1:]]


# ---- true arcs, for what our curve would squeeze. The file of the icon says why, in CURVE

@dataclass(frozen=True)
class Arc:
    """a piece of a true circle, or of an ellipse: h and v are half its width and height, `slant` turns it. It runs from
    the angle `start` to `end` in degrees, 0 is right and 90 below, so a growing angle runs clockwise. It stands in a
    list of points between corners and other arcs. `aside` is how far it lies beside the ellipse it is made from"""
    x: float
    y: float
    h: float
    v: float
    start: float
    end: float
    slant: float = 0
    aside: float = 0

    @property
    def circle(self):
        return self.h == self.v

    def at(self, angle):
        """the point at an angle"""
        c, s = math.cos(math.radians(angle)), math.sin(math.radians(angle))
        far = math.hypot(self.v * c, self.h * s)
        px, py = self.h * c + self.aside * self.v * c / far, self.v * s + self.aside * self.h * s / far
        c, s = math.cos(math.radians(self.slant)), math.sin(math.radians(self.slant))
        return self.x + px * c - py * s, self.y + px * s + py * c

    def way(self, angle):
        """the direction in which it runs at an angle, one long"""
        c, s = math.cos(math.radians(angle)), math.sin(math.radians(angle))
        px, py, c, s = -self.h * s, self.v * c, math.cos(math.radians(self.slant)), math.sin(math.radians(self.slant))
        far = math.copysign(math.hypot(px, py), self.end - self.start)
        return (px * c - py * s) / far, (px * s + py * c) / far

    @property
    def first(self):
        return self.at(self.start)

    @property
    def last(self):
        return self.at(self.end)

    def beside(self, g):
        """the same arc, g further to its left as it runs: that is outward on a body, which runs clockwise"""
        g = g if self.end > self.start else -g
        if self.circle:
            if self.h + g <= 0:
                raise ValueError(f'an arc of {self.h:.1f} has no room for a line of {-g:.1f} beside it')
            return replace(self, h=self.h + g, v=self.v + g)
        return replace(self, aside=self.aside + g)

    def turned(self, degrees, x=12, y=12):
        px, py = turn([(self.x, self.y)], degrees, x, y)[0]
        if self.circle:
            return replace(self, x=px, y=py, start=self.start + degrees, end=self.end + degrees)
        return replace(self, x=px, y=py, slant=self.slant + degrees)

    def moved(self, x, y):
        return replace(self, x=self.x + x, y=self.y + y)

    def back(self):
        """the same arc, run the other way"""
        return replace(self, start=self.end, end=self.start)

    def angle(self, p, near):
        """the angle of a point on a circle, counted so that it is close to `near`"""
        a = math.degrees(math.atan2(p[1] - self.y, p[0] - self.x))
        return a + 360 * round((near - a) / 360)

    def bends(self):
        """as few curve pieces as there can be, one for 90 degrees at most"""
        n = max(1, math.ceil(abs(self.end - self.start) / 90 - 1e-6))
        step = (self.end - self.start) / n
        out = []
        for k in range(n):
            a, b = self.start + step * k, self.start + step * (k + 1)
            p, q, u, w = self.at(a), self.at(b), self.way(a), self.way(b)
            one, two = self._handles(a, b)
            out.append((p, (p[0] + u[0] * one, p[1] + u[1] * one), (q[0] - w[0] * two, q[1] - w[1] * two), q))
        return out

    def _handles(self, a, b):
        """how long the two handles of a piece are. Known for a circle; beside an ellipse the best pair is searched"""
        k = 4 / 3 * math.tan(math.radians(abs(b - a)) / 4)
        if self.circle:
            return k * self.h, k * self.h
        turned, aside = math.radians(a), self.aside
        one = k * math.hypot(self.h * math.sin(turned), self.v * math.cos(turned))
        two = k * math.hypot(self.h * math.sin(math.radians(b)), self.v * math.cos(math.radians(b)))
        if not aside:
            return one, two
        turns = 180 * math.floor(min(a, b) / 180)       # half a turn on it is the same piece, and so it is elsewhere
        return _beside_ellipse(Arc(0, 0, self.h, self.v, a - turns, b - turns, aside=aside), one, two)


@cache
def _beside_ellipse(piece, one, two):
    """the two handles that keep a piece closest to the line beside its ellipse. The search is slow and the same piece
    comes back many times, so what it found is kept"""
    a, b = piece.start, piece.end
    p, q, u, w = piece.at(a), piece.at(b), piece.way(a), piece.way(b)
    real = [piece.at(a + (b - a) * i / 160) for i in range(161)]

    def off(pair):
        bend = p, (p[0] + u[0] * pair[0], p[1] + u[1] * pair[0]), (q[0] - w[0] * pair[1], q[1] - w[1] * pair[1]), q
        far = 0
        for t in (.1, .2, .3, .4, .5, .6, .7, .8, .9):
            m = [sum(f * c[i] for f, c in zip(((1 - t)**3, 3 * t * (1 - t)**2, 3 * t * t * (1 - t), t**3), bend))
                 for i in (0, 1)]
            far = max(far, _from_line(m, real))
        return far
    best, far, step = (one, two), off((one, two)), max(one, two) * .2
    while step > .002:
        tries = [(max(.05, best[0] + i * step), max(.05, best[1] + j * step))
                 for i in (-1, 0, 1) for j in (-1, 0, 1) if i or j]
        closer, better = min((off(pair), pair) for pair in tries)
        if closer < far - 1e-9:
            best, far = better, closer
        else:
            step /= 2
    return best


def arc(x, y, r, start, end):
    """a true arc around x, y. 0 is right, 90 below; from a small to a large angle it runs clockwise"""
    return Arc(x, y, r, r, start, end)


def wheel(x, y, r):
    """a whole true circle as points"""
    return [arc(x, y, r, 0, 360)]


def ellipse(x, y, h, v, turned=0):
    """a whole ellipse as points: h and v are half its width and height"""
    return [Arc(x, y, h, v, 0, 360, turned)]


def _from_line(p, points):
    """how far p lies from a line through many points"""
    i = min(range(len(points)), key=lambda k: math.dist(p, points[k]))
    out = []
    for a, b in zip(points[max(0, i - 1):i + 1], points[max(0, i - 1) + 1:i + 2]):
        d = unit(a, b)
        t = min(max((p[0] - a[0]) * d[0] + (p[1] - a[1]) * d[1], 0), math.dist(a, b))
        out.append(math.dist(p, (a[0] + d[0] * t, a[1] + d[1] * t)))
    return min(out)


def _round(points):
    return any(isinstance(p, Arc) for p in points)


def _start(p):
    return p.first if isinstance(p, Arc) else p[:2]


def _stop(p):
    return p.last if isinstance(p, Arc) else p[:2]


def ends(points):
    """the first and the last point of a line, which may begin or end with an arc"""
    return _start(points[0]), _stop(points[-1])


def _crossing(one, two, near):
    """where two circles, or a line given as (point, direction) and a circle, cross. The place nearest to `near`"""
    if isinstance(one, Arc):
        apart = math.dist((one.x, one.y), (two.x, two.y))
        along = (one.h**2 - two.h**2 + apart**2) / (2 * apart)
        d = unit((one.x, one.y), (two.x, two.y))
        foot, high = (one.x + d[0] * along, one.y + d[1] * along), one.h**2 - along**2
        d = -d[1], d[0]
    else:
        p, d = one
        along = (two.x - p[0]) * d[0] + (two.y - p[1]) * d[1]
        foot = p[0] + d[0] * along, p[1] + d[1] * along
        high = two.h**2 - math.dist(foot, (two.x, two.y))**2
    if high < 0:
        raise ValueError(f'an arc and what it meets near ({near[0]:.1f}, {near[1]:.1f}) no longer reach each other')
    high = math.sqrt(high)
    both_places = ((foot[0] + s * high * d[0], foot[1] + s * high * d[1]) for s in (1, -1))
    return min(both_places, key=lambda q: math.dist(q, near))


def _aside(points, g, least, closed=True):
    """`grow` for points with arcs. Also one side of an open line, g to the left of it"""
    n, out = len(points), []
    ways = []       # for every point: how the form arrives there and how it leaves
    for i, p in enumerate(points):
        before, after = points[i - 1], points[(i + 1) % n]
        come = p.way(p.start) if isinstance(p, Arc) else None
        go = p.way(p.end) if isinstance(p, Arc) else None
        if (closed or i) and n > 1 and math.dist(_stop(before), _start(p)) > TOUCH:
            come = unit(_stop(before), _start(p))
        elif (closed or i) and n > 1:
            come = before.way(before.end) if isinstance(before, Arc) else come
        if (closed or i < n - 1) and n > 1 and math.dist(_stop(p), _start(after)) > TOUCH:
            go = unit(_stop(p), _start(after))
        elif (closed or i < n - 1) and n > 1:
            go = after.way(after.start) if isinstance(after, Arc) else go
        ways.append((come or go, go or come))
    for i, p in enumerate(points):
        come, go = ways[i]
        if not isinstance(p, Arc):
            out.append(_shift(_corner(p), come, go, g, least))
            continue
        moved, ends = p.beside(g), []
        for which, way, other in ((p.start, come, points[i - 1]), (p.end, go, points[(i + 1) % n])):
            own, here = p.way(which), p.at(which)
            if abs(own[0] * way[1] - own[1] * way[0]) < .01:      # it runs on smoothly
                ends.append(which)
                continue
            if not p.circle:
                raise ValueError('an ellipse stands alone or runs on smoothly')
            touches = isinstance(other, Arc) and min(math.dist(here, other.first), math.dist(here, other.last)) < TOUCH
            line = (here[0] + way[1] * g, here[1] - way[0] * g), way
            cross = _crossing(other.beside(g), moved, here) if touches else _crossing(line, moved, here)
            ends.append(moved.angle(cross, which))
        out.append(replace(moved, start=ends[0], end=ends[1]))
    for i, p in enumerate(out):     # bends that no longer fit share what is left of the edge, as in _fit
        q = out[(i + 1) % n]
        if (closed or i < n - 1) and n > 1:
            wants = [0 if isinstance(c, Arc) else c[2][k] for c, k in ((p, 1), (q, 0))]
            fits = min(1, math.dist(_stop(p), _start(q)) / max(1e-6, sum(wants)))
            for c, k in ((p, 1), (q, 0)):
                if not isinstance(c, Arc):
                    c[2][k] *= fits
    return out


def _outline_with_arcs(points):
    """`outline` for points with arcs. Where an arc does not run on smoothly it leaves a raw corner, for `soften`"""
    path, n = pathops.Path(), len(points)
    pen = path.getPen()
    now = None

    def to(p):
        nonlocal now
        if now is None:
            pen.moveTo(p)
        elif math.dist(now, p) > 1e-6:
            pen.lineTo(p)
        now = p

    def bend(piece, kept):
        nonlocal now
        to(piece[0])
        pen.curveTo(*piece[1:])
        kept.append(piece)
        now = piece[3]
    for i, p in enumerate(points):
        if isinstance(p, Arc):
            for piece in p.bends():
                bend(piece, CIRCLES)
            continue
        c, before, after = _corner(p), _stop(points[i - 1]), _start(points[(i + 1) % n])
        ra, rb = pair(c[2])
        # a bend shares its edge with the bend of a corner, an arc needs nothing of it
        for k, (other, far) in enumerate(((points[i - 1], before), (points[(i + 1) % n], after))):
            wants = 0 if isinstance(other, Arc) else pair(_corner(other)[2])[1 - k]
            room, own = math.dist(c[:2], far), (ra, rb)[k]
            if own + wants > room * 1.12 + .02:
                place = f'({c[0]:.1f}, {c[1]:.1f})'
                raise ValueError(f'the bend at {place} needs {own + wants:.1f}, the edge is {room:.1f}')
            fits = own * min(1, room / max(1e-6, own + wants))
            ra, rb = (fits, rb) if k == 0 else (ra, fits)
        if not (ra or rb):
            to(c[:2])
            continue
        a, b = unit(c, before), unit(c, after)
        bend(tuple((c[0] + u[0] * far, c[1] + u[1] * far)
                   for u, far in ((a, ra), (a, ra * (1 - HANDLE)), (b, rb * (1 - HANDLE)), (b, rb))), DRAWN)
    pen.closePath()
    return path


def _stroke_with_arcs(points, w, longer, end):
    """`stroke` for points with arcs. An arc at an end can not be made longer"""
    p = list(points)
    for i, j, by in ((0, 1, longer[0]), (-1, -2, longer[1])):
        if by and not isinstance(p[i], Arc):
            u = unit(_stop(p[j]) if i else _start(p[j]), p[i])
            p[i] = (p[i][0] + u[0] * by, p[i][1] + u[1] * by, *p[i][2:])
    sides = []
    for s in (1, -1):
        side = _aside(p, s * w / 2, .45, closed=False)
        for i in (0, -1):
            if not isinstance(side[i], Arc):
                side[i][2] = [end, end]
        sides.append(side)
    back = [q.back() if isinstance(q, Arc) else [q[0], q[1], pair(q[2])[::-1]] for q in reversed(sides[1])]
    return outline(sides[0] + back)


def _op(a, b, how):
    return pathops.op(a, b, how, fix_winding=True)


def add(a, b):
    """both forms as one"""
    return _op(a, b, pathops.PathOp.UNION)


def cut(a, b):
    """a without b"""
    return _op(a, b, pathops.PathOp.DIFFERENCE)


def both(a, b):
    """what a and b share"""
    return _op(a, b, pathops.PathOp.INTERSECTION)


# ---- soft corners: whatever joins and cuts leave raw is rounded with our curve

def contours(path):
    """a path as lists of segments: a line is (start, end), a bend (start, handle, handle, end)"""
    rec, out = RecordingPen(), []
    path.draw(rec)
    for op, args in rec.value:
        if op == 'moveTo':
            out.append([])
            first = now = args[0]
        elif op == 'lineTo':
            out[-1].append((now, args[0]))
            now = args[0]
        elif op == 'curveTo':
            out[-1].append((now, *args))
            now = args[-1]
        elif op == 'qCurveTo':
            q = [now, *args]
            assert len(q) == 3
            out[-1].append((q[0], toward(q[0], q[1], 2 / 3), toward(q[2], q[1], 2 / 3), q[2]))
            now = q[2]
        elif op == 'closePath':
            if math.dist(now, first) > 1e-6:
                out[-1].append((now, first))
    return [[s for s in c if math.dist(s[0], s[-1]) > .004] for c in out if len(c) > 1]


def _cubic(s):
    return s if len(s) == 4 else (s[0], toward(s[0], s[1], 1 / 3), toward(s[0], s[1], 2 / 3), s[1])


def _length(s):
    return math.dist(*s) if len(s) == 2 else calcCubicArcLength(*s)


def _split(s, at):
    if len(s) == 2:
        m = toward(s[0], s[1], at / _length(s))
        return (s[0], m), (m, s[1])
    lo, hi = 0, 1
    for _ in range(24):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if _length(splitCubicAtT(*s, t)[0]) < at else (lo, t)
    return splitCubicAtT(*s, t)


def _heading(s, last):
    p = [q for q in (reversed(s) if last else s)]
    q = next((q for q in p[1:] if math.dist(q, p[0]) > 1e-3), p[-1])
    a = math.atan2(q[1] - p[0][1], q[0] - p[0][0])
    return a + math.pi if last else a


def raw(contour, degrees=14):
    """the places where a contour turns at once: (index of the segment that starts there, angle)"""
    out = []
    for i, s in enumerate(contour):
        t = (_heading(s, False) - _heading(contour[i - 1], True) + math.pi) % (2 * math.pi) - math.pi
        if abs(t) > math.radians(degrees):
            out.append((i, t))
    return out


def _trim(run, start, end):
    run = list(run)
    for by, first in ((start, True), (end, False)):
        while by > 1e-6 and run:
            s = run[0 if first else -1]
            n = _length(s)
            if n <= by + 1e-4 and len(run) > 1:
                run.pop(0 if first else -1)
                by -= n
                continue
            a, b = _split(s, by if first else n - by)
            run[0 if first else -1] = b if first else a
            break
    return run


def _meet(s, e, node):
    """where the tangents at the end of s and the start of e cross, so a joint runs on smoothly"""
    a, b, p, q = _heading(s, True), _heading(e, False), s[-1], e[0]
    w = math.cos(a) * math.sin(b) - math.sin(a) * math.cos(b)
    if abs(w) < .1:
        return node
    t = ((q[0] - p[0]) * math.sin(b) - (q[1] - p[1]) * math.cos(b)) / w
    m = p[0] + math.cos(a) * t, p[1] + math.sin(a) * t
    return m if t > 0 and math.dist(m, node) < .6 * max(math.dist(p, node), .2) else node


def _area(contour):
    """twice the area inside; the sign tells which way the contour runs"""
    return sum(s[0][0] * s[-1][1] - s[-1][0] * s[0][1] for s in contour)


def soften(path, out=END, inn=INSIDE):
    """rounds every raw corner that joins and cuts left, with our curve: out on the outside, inn on the inside"""
    shapes = contours(path)
    if not shapes:
        return path
    ink = math.copysign(1, _area(max(shapes, key=lambda c: abs(_area(c)))))
    result = pathops.Path()
    pen = result.getPen()
    for contour in shapes:
        spots = raw(contour)
        if spots:
            contour = _rounded(contour, spots, ink, out, inn)
        pen.moveTo(contour[0][0])
        for s in contour:
            pen.lineTo(s[1]) if len(s) == 2 else pen.curveTo(*s[1:])
        pen.closePath()
    return result


def _rounded(contour, spots, ink, out, inn):
    """the contour with a bend at every raw spot"""
    starts = [i for i, _ in spots]
    contour = contour[starts[0]:] + contour[:starts[0]]
    starts = [i - starts[0] for i in starts] + [len(contour)]
    runs = [contour[a:b] for a, b in zip(starts, starts[1:])]  # what lies between two raw corners
    room = [sum(map(_length, run)) for run in runs]
    size = []
    for k, (_, turned) in enumerate(spots):
        outside = turned * ink > 0
        narrow = max(0, abs(turned) - math.pi / 2)  # a narrow point needs a larger bend
        want = (out if outside else inn) * (1 + narrow * (1.6 if outside else .4))
        size.append(min(want, room[k - 1] * .47, room[k] * .47))
    trimmed = [_trim(run, size[k], size[(k + 1) % len(runs)]) for k, run in enumerate(runs)]
    result = []
    for k, run in enumerate(trimmed):
        following = trimmed[(k + 1) % len(trimmed)][0]
        corner = _meet(run[-1], following, runs[k][-1][-1])
        a, b = run[-1][-1], following[0]
        bend = a, toward(a, corner, HANDLE), toward(b, corner, HANDLE), b
        DRAWN.append(bend)
        result += [*run, bend]
    return result


# ---- svg

def _number(v):
    return (f'{v:.2f}'.rstrip('0').rstrip('.') or '0').replace('-0.', '-.') if abs(v) > .004 else '0'


def _point(p):
    return f'{_number(p[0])} {_number(p[1])}'


def path_data(path):
    """the d of an svg path: M, L, C and Z, two decimals"""
    out = ''
    for c in contours(path):
        out += 'M' + _point(c[0][0])
        for k, s in enumerate(c):
            if len(s) == 4:
                out += 'C' + ' '.join(map(_point, s[1:]))
            elif k < len(c) - 1:
                out += 'L' + _point(s[1])
        out += 'Z'
    return out
