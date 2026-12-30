"""The curve of spline and the cursor of square-mouse-pointer below it."""
from softstone_icons.parts import *

LUCIDE = 'spline-pointer'
CATEGORY = 'layout'
TAGS = 'edit path, curve, bezier, cursor'
STATUS = 'approved'


def draw():
    nodes = (5, 19), (19, 5)
    way = line((5, 17), (5, 5, 11.9), (17, 5))
    ends = [[clear(round_form(x, y, 2.6)), body(round_form(x, y, 3.6))] for x, y in nodes]
    shape = [(9.9, 9.9, 1.8), (25, 16.1, 1.8), (18.5, 18.5, 1), (16.1, 25, 1.8)]
    white, shape = grow(shape, -LINE), blunt(blunt(blunt(shape, 3, 2.2, 1.2), 1, 2.2, 1.2), 0, .9)
    return Icon(way, ends, body(shape, white=white))
