"""One shaft with a head at each end."""
from softstone_icons.parts import *

LUCIDE = 'move-vertical'
CATEGORY = 'arrows'
TAGS = 'resize, height, drag, stretch'
STATUS = 'approved'


def draw():
    return Icon(arrow(90, long=20.4, wing=5, bend=2.6), arrow(270, long=20.4, wing=5, bend=2.6), sign=True)
