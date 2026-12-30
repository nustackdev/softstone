"""The two bars of circle-pause in a stop sign."""
from softstone_icons.parts import *

LUCIDE = 'octagon-pause'
CATEGORY = 'status'
TAGS = 'hold, wait, halt, stop'
STATUS = 'approved'


def draw():
    k, b = 7.65, 1.8        # where a side ends, and the bend of all corners
    corner = [(k, 1.5, b), (24 - k, 1.5, b)]
    return Icon(
        body([p for turned in range(0, 360, 90) for p in turn(corner, turned)]),
        line((9, 7.8), (9, 16.2)),
        line((15, 7.8), (15, 16.2)),
    )
