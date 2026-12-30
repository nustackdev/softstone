"""The corners of a frame around a small screen."""
from softstone_icons.parts import *

LUCIDE = 'fullscreen'
CATEGORY = 'layout'
TAGS = 'full screen, present, enlarge, display'
STATUS = 'approved'


def draw():
    return Icon(corners(3, 4, 3.4), body(box(6, 7.5, 18, 16.5, 2.2, 2.2, 3.4, 2.2)), sign=True)
