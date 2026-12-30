"""The arrow, turned left."""
from nuglyph.parts import *

LUCIDE = 'arrow-left'
CATEGORY = 'arrows'
TAGS = 'back, previous, return'
STATUS = 'approved'


def draw():
    return Icon(arrow(180), sign=True)
