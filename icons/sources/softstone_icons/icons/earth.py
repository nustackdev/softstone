"""A true round body and the coasts of three lands, each a line from rim to rim."""
from softstone_icons.parts import *

LUCIDE = 'earth'
CATEGORY = 'things'
TAGS = 'world, planet, global, map, continent'
STATUS = 'approved'
CURVE = 'the earth is a ball, with our curve it is a window or a screen'


def draw():
    return Icon(
        body(wheel(12, 12, 10.5)),
        line((8, 2.4), (8, 7.4, 2.6), (12.4, 7.4, 2), (12.4, 11.6, 2), (16.9, 11.6, 2), (16.9, 7.4, 2), (21.4, 7.4)),
        line((1.6, 11.4), (7.2, 11.4, 2.3), (7.2, 16, 2.3), (11.4, 16, 2), (11.4, 22.4)),
        line((21.8, 15.6), (15.6, 15.6, 3), (15.6, 21.8)),
    )
