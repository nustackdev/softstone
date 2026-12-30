"""Two small chevrons, one after the other."""
from softstone_icons.parts import *

LUCIDE = 'chevrons-left'
CATEGORY = 'signs'
TAGS = 'rewind, skip back, collapse, start'
STATUS = 'approved'


def draw():
    return Icon([chevron(180, x=x, w=5, h=11.4, bend=2.4) for x in (8.2, 15.2)], sign=True)
