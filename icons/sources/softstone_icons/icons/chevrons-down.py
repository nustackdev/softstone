"""Two small chevrons, one above the other."""
from softstone_icons.parts import *

LUCIDE = 'chevrons-down'
CATEGORY = 'signs'
TAGS = 'to the bottom, expand, lowest, more'
STATUS = 'approved'


def draw():
    return Icon([chevron(90, y=y, w=5, h=11.4, bend=2.4) for y in (8.8, 15.8)], sign=True)
