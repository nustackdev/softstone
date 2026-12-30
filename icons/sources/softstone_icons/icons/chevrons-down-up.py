"""Two small chevrons, tip to tip."""
from softstone_icons.parts import *

LUCIDE = 'chevrons-down-up'
CATEGORY = 'signs'
TAGS = 'collapse, fold, less'
STATUS = 'approved'


def draw():
    return Icon(chevron(90, y=6.4, w=5, h=11.4, bend=2.4), chevron(270, y=17.6, w=5, h=11.4, bend=2.4), sign=True)
