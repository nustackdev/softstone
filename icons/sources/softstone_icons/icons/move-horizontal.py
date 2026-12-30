"""One shaft with a head at each end."""
from softstone_icons.parts import *

LUCIDE = 'move-horizontal'
CATEGORY = 'arrows'
TAGS = 'resize, width, drag sideways, stretch'
STATUS = 'approved'


def draw():
    return Icon(arrow(0, long=20.4, wing=5, bend=2.6), arrow(180, long=20.4, wing=5, bend=2.6), sign=True)
