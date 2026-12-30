"""A level line in a square on its point."""
from softstone_icons.parts import *

LUCIDE = 'diamond-minus'
CATEGORY = 'status'
TAGS = 'remove, subtract, keyframe'
STATUS = 'approved'


def draw():
    return Icon(body([turn([(12, .1, 3.4)], 90 * k)[0] for k in range(4)]), minus_mark(r=4.6))
