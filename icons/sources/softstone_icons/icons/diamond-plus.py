"""A plus in a square on its point."""
from softstone_icons.parts import *

LUCIDE = 'diamond-plus'
CATEGORY = 'status'
TAGS = 'add, new, keyframe, insert'
STATUS = 'approved'


def draw():
    return Icon(body([turn([(12, .1, 3.4)], 90 * k)[0] for k in range(4)]), plus_mark(r=4.6))
