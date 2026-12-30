"""The chevron, turned left."""
from nuglyph.parts import *

LUCIDE = 'chevron-left'
CATEGORY = 'signs'
TAGS = 'back, previous, collapse'
STATUS = 'approved'


def draw():
    return Icon(chevron(180, x=11.6), sign=True)
