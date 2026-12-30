"""The arrow, turned into the corner."""
from nuglyph.parts import *

LUCIDE = 'arrow-up-right'
CATEGORY = 'arrows'
TAGS = 'open, link out, grow'
STATUS = 'approved'


def draw():
    return Icon(arrow(-45, long=19.4), sign=True)
