"""Two small chevrons, back to back."""
from softstone_icons.parts import *

LUCIDE = 'chevrons-up-down'
CATEGORY = 'signs'
TAGS = 'select, sort, choose'
STATUS = 'approved'


def draw():
    return Icon(chevron(270, y=6.2, w=5, h=11.4, bend=2.4), chevron(90, y=17.8, w=5, h=11.4, bend=2.4), sign=True)
