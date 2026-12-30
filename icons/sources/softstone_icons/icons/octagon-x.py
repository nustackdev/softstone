"""An x in a stop sign."""
from softstone_icons.parts import *

LUCIDE = 'octagon-x'
CATEGORY = 'status'
TAGS = 'error, stop, failed, cancel'
STATUS = 'approved'


def draw():
    k, b = 7.65, 1.8        # where a side ends, and the bend of all corners
    corner = [(k, 1.5, b), (24 - k, 1.5, b)]
    return Icon(body([p for turned in range(0, 360, 90) for p in turn(corner, turned)]), x_mark(r=3.8))
