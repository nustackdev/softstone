"""Two small chevrons, one after the other."""
from softstone_icons.parts import *

LUCIDE = 'chevrons-right'
CATEGORY = 'signs'
TAGS = 'fast forward, skip, expand, end'
STATUS = 'approved'


def draw():
    return Icon([chevron(0, x=x, w=5, h=11.4, bend=2.4) for x in (8.8, 15.8)], sign=True)
