"""A line between two nodes, and a bend that touches it."""
from softstone_icons.parts import *

LUCIDE = 'tangent'
CATEGORY = 'layout'
TAGS = 'line, curve, geometry, touch'
STATUS = 'approved'
ALLOWED = {'thick': 'the bend lies on the line where it touches it', 'white': 'it leaves the line in two narrow wedges'}


def draw():
    nodes = (4.8, 16.6), (16.6, 4.8)
    return Icon(
        line(*nodes), line((13, 22.6), (7.4, 7.4, 14), (22.6, 13)),
        [[clear(round_form(x, y, 2.6)), body(round_form(x, y, 3.6))] for x, y in nodes],
    )
