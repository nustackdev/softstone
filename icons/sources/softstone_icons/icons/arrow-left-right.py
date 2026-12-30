"""Two arrows, one back and one there."""
from softstone_icons.parts import *

LUCIDE = 'arrow-left-right'
CATEGORY = 'arrows'
TAGS = 'swap, exchange, transfer, switch'
STATUS = 'approved'


def draw():
    return Icon(arrow(180, y=7, long=19.6, wing=5, bend=2.6), arrow(0, y=17, long=19.6, wing=5, bend=2.6), sign=True)
