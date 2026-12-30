"""Two small chevrons, one above the other."""
from softstone_icons.parts import *

LUCIDE = 'chevrons-up'
CATEGORY = 'signs'
TAGS = 'to the top, collapse, highest, priority'
STATUS = 'approved'


def draw():
    return Icon([chevron(270, y=y, w=5, h=11.4, bend=2.4) for y in (8.2, 15.2)], sign=True)
