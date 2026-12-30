"""The three columns of `square-kanban` in the frame of `square-dashed`."""
from softstone_icons.parts import *

LUCIDE = 'square-dashed-kanban'
CATEGORY = 'status'
TAGS = 'board, backlog, draft, columns, tasks'
STATUS = 'approved'


def draw():
    frame = grow(box(1.5, 1.5, 22.5, 22.5, 3.2), -LINE / 2)
    gaps = [box(x, 0, x + 3, 24, 0) for x in (6, 15)]
    return Icon(
        line(*frame, closed=True),
        [(clear(gap), clear(turn(gap, 90))) for gap in gaps],
        line((7.25, 6.2), (7.25, 14.6)), line((12, 6.2), (12, 11)), line((16.75, 6.2), (16.75, 17.4)),
        sign=True,
    )
