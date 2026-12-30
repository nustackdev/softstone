"""The leaf with seven fingers on a short stalk. The fingers are too narrow for white."""
from softstone_icons.parts import *

LUCIDE = 'cannabis'
CATEGORY = 'things'
TAGS = 'leaf, weed, hemp, marijuana, plant'
STATUS = 'approved'
ALLOWED = {'thick': 'the fingers end narrow and solid', 'white': 'the white ends narrow in each finger'}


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
    return Icon(body(leaf(4.6, 15, 1, 1.6), white=leaf(2.6, 0, .43, .6)), line((12, 16.6), (12, 22.8), ink=True))
