"""The four corners of a sheet, pushed out."""
from nuglyph.parts import *

LUCIDE = 'maximize'
CATEGORY = 'layout'
TAGS = 'full screen, expand, enlarge, corners'
STATUS = 'approved'


def draw():
    return Icon(corners(3, 5.6, 4), sign=True)
