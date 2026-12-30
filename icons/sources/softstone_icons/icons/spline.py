"""Two nodes and one bend of our curve between them."""
from softstone_icons.parts import *

LUCIDE = 'spline'
CATEGORY = 'layout'
TAGS = 'path, curve, bezier, vector'
STATUS = 'approved'


def draw():
    nodes = (5, 19), (19, 5)
    way = line((5, 17), (5, 5, 11.9), (17, 5))
    ends = [[clear(round_form(x, y, 2.6)), body(round_form(x, y, 3.6))] for x, y in nodes]
    return Icon(way, ends)
