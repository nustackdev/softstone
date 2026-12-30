"""The arrow, turned into the corner."""
from softstone_icons.parts import *

LUCIDE = 'arrow-up-left'
CATEGORY = 'arrows'
TAGS = 'back, corner, top left'
STATUS = 'approved'


def draw():
    return Icon(arrow(-135, long=19.4), sign=True)
