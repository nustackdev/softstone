"""A line and a dot in a stop sign. Its corners are firm, or it is circle-alert."""
from softstone_icons.parts import *

LUCIDE = 'octagon-alert'
CATEGORY = 'status'
TAGS = 'stop, warning, error, danger'
STATUS = 'approved'


def draw():
    k, b = 7.65, 1.8        # where a side ends, and the bend of all corners
    corner = [(k, 1.5, b), (24 - k, 1.5, b)]
    return Icon(
        body([p for turned in range(0, 360, 90) for p in turn(corner, turned)]),
        line((12, 6.6), (12, 13)),
        dot(12, 16.8),
    )
