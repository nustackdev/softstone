"""Shared drawings and everything an icon file needs: from softstone_icons.parts import *

Use these instead of drawing a page, a person or an arrow again. A change here
changes every icon that uses it."""
import math

from softstone_icons.icon import Icon, body, clear, dot, hole, line, opening, over, seam
from softstone_icons.pen import (
    BIG,
    END,
    FIRM,
    GAP,
    HANDLE,
    LINE,
    REACH,
    arc,
    blunt,
    box,
    ellipse,
    grow,
    mirror,
    move,
    round_form,
    turn,
    wheel,
)

__all__ = [
    'BIG', 'END', 'FIRM', 'GAP', 'HANDLE', 'LINE', 'REACH', 'Icon', 'math',
    'body', 'clear', 'dot', 'hole', 'line', 'opening', 'over', 'seam',
    'blunt', 'box', 'grow', 'mirror', 'move', 'round_form', 'turn',
    'arc', 'wheel', 'ellipse',      # natural curves: the file says why, CURVE = '...'
    'page', 'folder', 'circle', 'square', 'triangle', 'lens', 'corners', 'head', 'shoulders', 'feet', 'person',
    'plus_mark', 'minus_mark', 'x_mark', 'check_mark', 'chevron', 'arrow', 'turning', 'badge',
    'slash',
    'envelope', 'month', 'bell', 'eye', 'users',
]


# ---- containers

def page(fold=True):
    """a sheet: fold upper right, big bend lower right. Room for a mark: centre (12, 15.4), text lines from x 7.4"""
    out = [body([(3, 1.3, FIRM), (13.4, 1.3, 1.4), (21, 8.9, 1.4), (21, 22.7, BIG), (3, 22.7, FIRM)])]
    return out + ([line((12.9, 1.3), (12.9, 9.4, 1.8), (21, 9.4), hinge=(0, 2))] if fold else [])


def folder(seams=True):
    """a folder: big bend lower right. Room for a mark: centre (12, 13.8). The upper right corner is
    smaller than FIRM: the seam needs a straight side"""
    out = [body([(1.5, 3, FIRM), (9.3, 3, 1.5), (12, 6.2, 1.5), (22.5, 6.2, 3), (22.5, 21, BIG), (1.5, 21, FIRM)])]
    return out + ([seam((1.5, 11.5), (22.5, 11.5))] if seams else [])


def circle(r=10.5):
    """a plain round container"""
    return [body(round_form(12, 12, r))]


def square(bend=BIG):
    """a plain container on whole pixels: big bend lower right. Give a smaller bend if inner lines need the room"""
    return [body(box(1.5, 1.5, 22.5, 22.5, FIRM, FIRM, bend, FIRM))]


def triangle(x, y, side, turned=0):
    """three equal sides around (x, y), point up; turned by 90 it points right. One soft bend in each corner"""
    r, soft = side / math.sqrt(3), .4 * side
    return turn([(x, y - r, soft), (x + side / 2, y + r / 2, soft), (x - side / 2, y + r / 2, soft)], turned, x, y)


def head(x=12, y=6.4, r=4.8, tall=5.3):
    """a head is a little taller than wide, like the o of softstone display"""
    return body(round_form(x, y, r, tall))


def shoulders(l=3.2, r=20.8, top=13.6, bottom=22.8):
    """a bust: two big bends on two flat feet, open below in the outlined set"""
    w, h = (r - l) / 2, bottom - top
    return body(box(l, top, r, bottom, (h * .82, w * .8), (w * .8, h * .82), 1.5, 1.5))


def feet(l=3.2, r=20.8, bottom=22.8):
    """opens a bust below, so it stands on two feet in the outlined set"""
    return opening(box(l + LINE, bottom - 2.7, r - LINE, 25, 0))


def person():
    """a head on open shoulders"""
    return [head(), shoulders(), feet()]


def lens(c=10, r=7.6, end=21.7, **ring):
    """a ring around (c, c) and its handle, which ends at (end, end). For signs. What else is given goes to the ring"""
    edge = c + r * REACH / math.sqrt(2)
    return [line(*round_form(c, c, r), closed=True, **ring), line((edge, edge), (end, end))]


def corners(at, arm, bend):
    """the four corners of a frame. They stand at `at`; the arms are `arm` long, below 0 they point out of the frame"""
    corner = [(at, at + arm), (at, at, bend), (at + arm, at)]
    return [line(*turn(corner if arm > 0 else corner[::-1], 90 * k)) for k in range(4)]


# ---- marks: a sign inside a body or on its own; (x, y) is the middle, r half the size to the end of the line

def plus_mark(x=12, y=12, r=4):
    """two lines that cross"""
    return [line((x - r, y), (x + r, y)), line((x, y - r), (x, y + r))]


def minus_mark(x=12, y=12, r=4):
    """one level line"""
    return [line((x - r, y), (x + r, y))]


def x_mark(x=12, y=12, r=3.2):
    """two slants that cross"""
    return [line((x - r, y - r), (x + r, y + r)), line((x + r, y - r), (x - r, y + r))]


def check_mark(x=12, y=12, r=4):
    """a short arm, a bend, a long arm"""
    return [line((x - r, y + r * .1), (x - r * .22, y + r * .82, r * .4), (x + r, y - r * .72))]


def chevron(turned=0, x=12, y=12, w=7.4, h=14.2, bend=3):
    """points right; turned 90 is down, 180 left, 270 up"""
    return line(*turn([(x - w / 2, y - h / 2), (x + w / 2, y, bend), (x - w / 2, y + h / 2)], turned, x, y))


def arrow(turned=0, x=12, y=12, long=18.4, wing=7.6, bend=2.6):
    """a shaft and a bent head. points right; long is the whole length"""
    t = x + long / 2
    shaft = turn([(x - long / 2, y), (t - .6, y)], turned, x, y)
    tip = turn([(t - wing, y - wing), (t, y, bend), (t - wing, y + wing)], turned, x, y)
    return [line(*shaft), line(*tip)]


def turning(start, clockwise=False):
    """an arrow that turns: a true arc from the angle `start` round to a head at the upper left, or clockwise at the
    upper right. The arc runs on straight into the corner of the head, halfway between its wings. All of it is 2.4 when
    filled, or the head clots"""
    r, wing, side = 9.4, 6.6, 1 if clockwise else -1
    x, y = 12 + side * r, 12 - r * (math.sqrt(2) - 1)       # the tip, on the tangent of the end of the arc
    return [line(arc(12, 12, r, start, 315 if clockwise else -135), (x - side * .3, y - .3), heavy=2.4),
            line((x, y - wing), (x, y, .8), (x - side * wing, y), heavy=2.4)]


# ---- modifiers

MARKS = {'plus': plus_mark, 'minus': minus_mark, 'x': x_mark, 'check': check_mark}


def badge(kind, left=13, top=13):
    """a small mark in the lower right corner; everything before it keeps clear of the corner. Move `left` or `top` so
    the edge of the clear corner meets the lines of the icon about square, never along them"""
    r = {'x': 2.7, 'check': 3.7}.get(kind, 3.5)
    marks = MARKS[kind](18.6, 18.6, r)
    for m in marks:
        m.more['ink'] = True
    return [clear(box(left, top, 27, 27, 3.4, 0, 0, 0)), *marks]


def slash():
    """off: a line from corner to corner, upper left to lower right, on top of the icon"""
    return over(line((2.6, 2.6), (21.4, 21.4)))


# ---- things that come in many versions

def envelope(deep=15.2):
    """a letter with its flap; deep is how low the point of the flap comes. The upper corners are smaller than
    FIRM: the flap needs a straight side"""
    return [body(box(1.5, 3, 22.5, 21, 3, 3, 6.2, 6.2)), line((1.5, 8.3), (12, deep, 3.2), (22.5, 8.3))]


def month():
    """a calendar sheet with two rings"""
    out = [body(box(1.5, 3.5, 22.5, 22.5, FIRM, FIRM, BIG, FIRM)), line((1.5, 10), (22.5, 10))]
    for x in (7, 17):           # a ring crosses the edge: a line in outlined, a stub and a white slot in filled
        out += [line((x, 1.6), (x, 7.4), ink=True), seam((x, 4.9), (x, 7.3), longer=0)]
    return out


def bell(clapper=True):
    """a dome with a flared rim and a clapper"""
    dome = body(mirror([(1.9, 18, 1.2), (1.9, 15.6, 1.3), (5.5, 11.3, (3.6, 4)), (5.7, 1, (6.3, 6.2))]),
                white=mirror([(4.7, 16, .8), (7.6, 12, (2.4, 3)), (7.7, 3, (4.3, 4.2))]))
    return ([body(box(9, 16, 15, 22.3, .3, .3, 3, 3))] if clapper else []) + [dome]


def eye(pupil=True):
    """two bends for each lid and a round iris"""
    lid = body([
        (.2, 12, 3), (6.8, 4, (7.2, 5.2)), (17.2, 4, (5.2, 7.2)),
        (23.8, 12, 3), (17.2, 20, (7.2, 5.2)), (6.8, 20, (5.2, 7.2))])
    return [lid] + ([line(*round_form(12, 12, 2.9), closed=True)] if pupil else [])


def users():
    """one person in front of another"""
    return [head(18.3, 7, 3.6, 4.1), body(box(9, 13.2, 23, 21.6, (5, 6), (6, 5.6), 1.5, 1.5)), feet(9, 23, 21.6),
            head(8.3, 6, 4.4, 4.9), *over(shoulders(1, 15.6, 12.9, 22.7)), feet(1, 15.6, 22.7)]
