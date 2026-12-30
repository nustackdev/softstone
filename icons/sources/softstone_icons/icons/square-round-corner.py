"""A frame whose upper right corner is one wide bend and stands apart. Its other corners are firm, so there is only one.
The gaps are those of `square-dashed`."""
from softstone_icons.parts import *

LUCIDE = 'square-round-corner'
CATEGORY = 'status'
TAGS = 'radius, border, rounded, corner'
STATUS = 'approved'


def draw():
    frame = grow(box(1.5, 1.5, 22.5, 22.5, FIRM, 13, FIRM, FIRM), -LINE / 2)
    return Icon(
        line(*frame, closed=True), clear(box(6, 0, 9, 6, 0)), clear(box(18, 15, 24, 18, 0)),
        sign=True,
    )
