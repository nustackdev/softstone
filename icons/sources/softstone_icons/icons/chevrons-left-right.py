"""Two small chevrons, back to back."""
from softstone_icons.parts import *

LUCIDE = 'chevrons-left-right'
CATEGORY = 'signs'
TAGS = 'resize, widen, horizontal, code'
STATUS = 'approved'


def draw():
    return Icon(chevron(180, x=6.2, w=5, h=11.4, bend=2.4), chevron(0, x=17.8, w=5, h=11.4, bend=2.4), sign=True)
