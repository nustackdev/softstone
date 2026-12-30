"""An arrow that runs left to an upright line."""
from softstone_icons.parts import *

LUCIDE = 'arrow-left-to-line'
CATEGORY = 'arrows'
TAGS = 'back tab, start, first, outdent'
STATUS = 'approved'


def draw():
    return Icon(arrow(180, x=14.25, y=12, long=15.7, wing=6.8), line((2.5, 3.5), (2.5, 20.5)), sign=True)
