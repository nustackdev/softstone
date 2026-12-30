"""A cursor: an arrow head cut at its points, and a tail."""
from softstone_icons.parts import *

LUCIDE = 'mouse-pointer'
CATEGORY = 'layout'
TAGS = 'cursor, arrow, select, click'
STATUS = 'approved'


def draw():
    shape = [(1.2, 1.2, 2), (23.4, 9.4, 2), (14, 14, 1), (9.4, 23.4, 2)]
    white, shape = grow(shape, -LINE), blunt(blunt(blunt(shape, 3, 2.2, 1.2), 1, 2.2, 1.2), 0, .9)
    return Icon(body(shape, white=white), line((12.8, 12.8), (21, 21), heavy=2.8))
