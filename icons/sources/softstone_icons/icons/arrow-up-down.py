"""Two arrows, one up and one down."""
from softstone_icons.parts import *

LUCIDE = 'arrow-up-down'
CATEGORY = 'arrows'
TAGS = 'sort, reorder, vertical'
STATUS = 'approved'


def draw():
    return Icon(arrow(270, x=7, long=19.6, wing=5, bend=2.6), arrow(90, x=17, long=19.6, wing=5, bend=2.6), sign=True)
