"""The cursor lies along the usual slash, so this one runs the other way, as in lucide."""
from softstone_icons.parts import *

LUCIDE = 'mouse-pointer-2-off'
CATEGORY = 'layout'
TAGS = 'no cursor, no select, disabled'
STATUS = 'approved'


def draw():
    shape = [(.9, .9, 2.2), (25, 9.9, 2.2), (15.4, 15.4, 1), (9.9, 25, 2.2)]
    white, shape = grow(shape, -LINE), blunt(blunt(blunt(shape, 3, 2.2, 1.2), 1, 2.2, 1.2), 0, .9)
    return Icon(
        body(shape, white=white), clear([(25, -1), (-1, 25), (-2.9, 23.1), (23.1, -2.9)]),
        line((21.4, 2.6), (2.6, 21.4), ink=True),
    )
