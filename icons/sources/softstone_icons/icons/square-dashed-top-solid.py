"""The frame of `square-dashed` with a whole upper edge."""
from softstone_icons.parts import *

LUCIDE = 'square-dashed-top-solid'
CATEGORY = 'status'
TAGS = 'border top, edge, line, side'
STATUS = 'approved'


def draw():
    frame = grow(box(1.5, 1.5, 22.5, 22.5, 3.2), -LINE / 2)
    return Icon(
        line(*frame, closed=True),
        [(clear(box(x, 12, x + 3, 24, 0)), clear(box(0, x, 24, x + 3, 0))) for x in (6, 15)],
        sign=True,
    )
