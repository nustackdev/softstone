"""The four corners of a sheet, pushed out."""
from softstone_icons.parts import *

LUCIDE = 'maximize'
CATEGORY = 'layout'
TAGS = 'full screen, expand, enlarge, corners'
STATUS = 'approved'


def draw():
    return Icon(corners(3, 5.6, 4), sign=True)
