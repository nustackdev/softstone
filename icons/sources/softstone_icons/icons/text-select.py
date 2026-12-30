"""The frame of `square-dashed` with two rows of text."""
from softstone_icons.parts import *

LUCIDE = 'text-select'
CATEGORY = 'writing'
TAGS = 'select all, highlight, mark text, selection'
STATUS = 'approved'


def draw():
    frame = grow(box(1.5, 1.5, 22.5, 22.5, 3.2), -LINE / 2)
    gaps = [box(x, 0, x + 3, 24, 0) for x in (6, 15)]
    return Icon(
        line(*frame, closed=True),
        [(clear(gap), clear(turn(gap, 90))) for gap in gaps],
        line((7.4, 9.7), (16.6, 9.7), heavy=2.4), line((7.4, 14.3), (12.6, 14.3), heavy=2.4),
        sign=True,
    )
