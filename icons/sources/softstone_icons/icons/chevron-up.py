"""The chevron, turned up."""
from nuglyph.parts import *

LUCIDE = 'chevron-up'
CATEGORY = 'signs'
TAGS = 'collapse, close, less'
STATUS = 'approved'


def draw():
    return Icon(chevron(270, y=11.6), sign=True)
