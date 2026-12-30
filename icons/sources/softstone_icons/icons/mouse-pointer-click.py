"""A cursor without a tail, and three rays at its point. Lucide has four, they turn grey at 16."""
from softstone_icons.parts import *

LUCIDE = 'mouse-pointer-click'
CATEGORY = 'layout'
TAGS = 'cursor, press, select, tap'
STATUS = 'approved'


def draw():
    shape = [(6.8, 6.8, 2), (24.8, 14.2, 2), (17, 17, 1), (14.2, 24.8, 2)]
    white, shape = grow(shape, -LINE), blunt(blunt(blunt(shape, 3, 2.2, 1.2), 1, 2.2, 1.2), 0, .9)
    rays = [(10.6, 1.2), (10.6, 4.9)], [(1.2, 10.6), (4.9, 10.6)], [(2.8, 2.8), (5.4, 5.4)]
    return Icon(body(shape, white=white), [line(*ray, heavy=2.4) for ray in rays])
