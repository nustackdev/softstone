"""One shaft from corner to corner with a head at each end."""
from softstone_icons.parts import *

LUCIDE = 'move-diagonal-2'
CATEGORY = 'layout'
TAGS = 'resize, drag, stretch, corner'
STATUS = 'approved'


def draw():
    return Icon(arrow(45, long=25.6, wing=5, bend=2.6), arrow(-135, long=25.6, wing=5, bend=2.6), sign=True)
