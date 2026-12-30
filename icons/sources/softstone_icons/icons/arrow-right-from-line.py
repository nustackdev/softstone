"""An arrow that leaves an upright line and runs right."""
from softstone_icons.parts import *

LUCIDE = 'arrow-right-from-line'
CATEGORY = 'arrows'
TAGS = 'exit, start, push out, expand'
STATUS = 'approved'


def draw():
    return Icon(arrow(0, x=13.75, y=12, long=16.1, wing=6.8), line((2.5, 3.5), (2.5, 20.5)), sign=True)
