"""Off: the leaf, struck through. The lower half leans on the slash, the white runs along its upper side only."""
from softstone_icons.parts import *

LUCIDE = 'cannabis-off'
CATEGORY = 'things'
TAGS = 'no weed, drug free, hemp, prohibited'
STATUS = 'approved'
ALLOWED = {'thick': 'the fingers are solid', 'white': 'narrow in each finger', 'thin': 'a finger beside the slash'}


FINGERS = (0, 11.8), (50, 12), (96, 11.6), (141, 9)       # how far each is turned from upright, and its length


def at(far, turned, bend):
    a = math.radians(turned)
    return 12 - far * math.sin(a), 13 - far * math.cos(a), bend


def leaf(valley, side, tip, bend):
    """the left half, clockwise from the stalk to the top.
    `side` is how full a finger is, `tip` how much of its length is drawn"""
    out = [at(valley, 180, .6)]
    for (turned, long), beside in zip(FINGERS[::-1], (119.5, 73, 25, 0)):
        full = [at(long * .62, turned + k * side, .6) for k in (1, -1)] if side else [None, None]
        out += [full[0], at(long * tip, turned, bend)] + [full[1], at(valley, beside, .4)] * (turned > 0)
    return mirror([p for p in out if p])


def draw():
    return Icon(
        body(leaf(4.6, 15, 1, 1.6), white=leaf(2.6, 0, .39, .6)), line((12, 16.6), (12, 22.8), ink=True),
        clear(box(15.4, 17, 24, 24, 0)),
        clear([(0, 0), (24, 24), (25.9, 22.1), (1.9, -1.9)]),
        line((2.6, 2.6), (21.4, 21.4), ink=True),
    )
