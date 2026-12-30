"""Two arrows, one down and one up."""
from softstone_icons.parts import *

LUCIDE = 'arrow-down-up'
CATEGORY = 'arrows'
TAGS = 'sort, reorder, vertical, swap'
STATUS = 'approved'


def draw():
    return Icon(arrow(90, x=7, long=19.6, wing=5, bend=2.6), arrow(270, x=17, long=19.6, wing=5, bend=2.6), sign=True)
