"""A ring with its middle, and a line from there to a node on it. You look through the ring: only the node fills."""
from softstone_icons.parts import *

LUCIDE = 'radius'
CATEGORY = 'layout'
TAGS = 'circle, distance, corner, round'
STATUS = 'approved'


def draw():
    c, r = 11.6, 9.4
    edge = c + r * REACH / math.sqrt(2)
    return Icon(
        line(*round_form(c, c, r), closed=True, heavy=2.4), dot(c, c, 2.1), line((c, c), (edge, edge)),
        clear(round_form(edge, edge, 2.6)), body(round_form(edge, edge, 3.6)),
    )
