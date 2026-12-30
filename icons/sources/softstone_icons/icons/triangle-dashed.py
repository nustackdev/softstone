"""The frame of `triangle`: three whole corners and a dash on every side."""
from softstone_icons.parts import *

LUCIDE = 'triangle-dashed'
CATEGORY = 'status'
TAGS = 'draft, placeholder, shape, delta'
STATUS = 'approved'


def draw():
    gaps = [box(x, 16, x + 2.7, 25, 0) for x in (7.2, 14.1)]
    return Icon(
        line(*grow(triangle(12, 13.59, 27.4), -LINE / 2), closed=True),
        [clear(turn(gap, 120 * k, 12, 13.59)) for k in range(3) for gap in gaps],
        sign=True,
    )
