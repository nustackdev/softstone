"""A door with a pair of bends, open to the ground."""
from softstone_icons.parts import *

LUCIDE = 'house'
CATEGORY = 'things'
TAGS = 'home, start, main'
STATUS = 'approved'


def draw():
    return Icon(
        body([(12, 1, 3.8), (22.5, 9.9, 4), (22.5, 22.5, FIRM), (1.5, 22.5, FIRM), (1.5, 9.9, 4)]),
        line((8.1, 22.5), (8.1, 13, 2.8), (15.9, 13, 2.8), (15.9, 22.5)),
        opening(box(9.1, 19, 14.9, 24, 0)),
    )
