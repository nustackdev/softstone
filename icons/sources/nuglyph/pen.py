"""The pen: points, bends and closed forms.

There is one curve, |x|^3 + |y|^3 = r^3, the bend of nupen and nubend. It is stretched or laid into a slant, and nothing
else is drawn: no circles, no other handles.

A point is (x, y) or (x, y, bend). The bend is how far before and after the corner the edge starts to turn; a pair
(before, after) stretches it. The box is 24 x 24, y runs down, closed forms run clockwise."""
import math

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
CIRCLES = []    # every bend of a true circle, kept apart: the check allows it only where an icon asks for it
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
    """not our curve. Only for the icon that is named after this shape"""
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
    c, s = math.cos(math.radians(degrees)), math.sin(math.radians(degrees))
    return [(x + (p[0] - x) * c - (p[1] - y) * s, y + (p[0] - x) * s + (p[1] - y) * c, *p[2:]) for p in points]


def move(points, x, y):
    """the same points, x to the right and y down"""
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
