"""The corners of a frame, short and wide apart."""
from softstone_icons.parts import *

LUCIDE = 'scan'
CATEGORY = 'layout'
TAGS = 'camera, capture, viewfinder, read code'
STATUS = 'approved'


def draw():
    return Icon(corners(3, 4, 3.4), sign=True)
