"""The arrow, turned into the corner."""
from softstone_icons.parts import *

LUCIDE = 'arrow-down-right'
CATEGORY = 'arrows'
TAGS = 'decrease, falling, corner'
STATUS = 'approved'


def draw():
    return Icon(arrow(45, long=19.4), sign=True)
