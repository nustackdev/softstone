"""A minus in a stop sign: no entry."""
from softstone_icons.parts import *

LUCIDE = 'octagon-minus'
CATEGORY = 'status'
TAGS = 'no entry, stop, forbidden, remove'
STATUS = 'approved'


def draw():
    k, b = 7.65, 1.8        # where a side ends, and the bend of all corners
    corner = [(k, 1.5, b), (24 - k, 1.5, b)]
    return Icon(body([p for turned in range(0, 360, 90) for p in turn(corner, turned)]), minus_mark(r=4.6))
