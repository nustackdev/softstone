"""An arrow that leaves an upright line and runs left."""
from softstone_icons.parts import *

LUCIDE = 'arrow-left-from-line'
CATEGORY = 'arrows'
TAGS = 'exit, pull out, expand'
STATUS = 'approved'


def draw():
    return Icon(arrow(180, x=10.25, y=12, long=16.1, wing=6.8), line((21.5, 3.5), (21.5, 20.5)), sign=True)
