"""The four corners of maximize, turned to the middle."""
from nuglyph.parts import *

LUCIDE = 'minimize'
CATEGORY = 'layout'
TAGS = 'exit full screen, shrink, collapse, corners'
STATUS = 'approved'


def draw():
    return Icon(corners(8, -6, 4), sign=True)
