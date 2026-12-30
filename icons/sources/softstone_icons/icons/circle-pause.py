"""The two bars of `pause` in a round body."""
from softstone_icons.parts import *

LUCIDE = 'circle-pause'
CATEGORY = 'status'
TAGS = 'hold, wait, media, stop'
STATUS = 'approved'


def draw():
    return Icon(circle(), line((9, 7.8), (9, 16.2)), line((15, 7.8), (15, 16.2)))
