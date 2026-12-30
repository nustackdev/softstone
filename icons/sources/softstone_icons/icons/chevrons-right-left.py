"""Two small chevrons, tip to tip: `chevrons-down-up` turned."""
from softstone_icons.parts import *

LUCIDE = 'chevrons-right-left'
CATEGORY = 'signs'
TAGS = 'collapse, narrow, horizontal, shrink, code'
STATUS = 'approved'


def draw():
    return Icon(chevron(0, x=6.4, w=5, h=11.4, bend=2.4), chevron(180, x=17.6, w=5, h=11.4, bend=2.4), sign=True)
