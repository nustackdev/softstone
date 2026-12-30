"""The cursor of mouse-pointer without its tail, a little larger."""
from softstone_icons.parts import *

LUCIDE = 'mouse-pointer-2'
CATEGORY = 'layout'
TAGS = 'cursor, arrow, select, move'
STATUS = 'approved'


def draw():
    shape = [(.9, .9, 2.2), (25, 9.9, 2.2), (15.4, 15.4, 1), (9.9, 25, 2.2)]
    white, shape = grow(shape, -LINE), blunt(blunt(blunt(shape, 3, 2.2, 1.2), 1, 2.2, 1.2), 0, .9)
    return Icon(body(shape, white=white))
