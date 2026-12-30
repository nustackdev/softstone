"""The arrow, turned into the corner."""
from softstone_icons.parts import *

LUCIDE = 'arrow-down-left'
CATEGORY = 'arrows'
TAGS = 'incoming, receive, corner'
STATUS = 'approved'


def draw():
    return Icon(arrow(135, long=19.4), sign=True)
