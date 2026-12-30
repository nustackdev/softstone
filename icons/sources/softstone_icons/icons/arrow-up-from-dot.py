"""An arrow that rises from a dot."""
from softstone_icons.parts import *

LUCIDE = 'arrow-up-from-dot'
CATEGORY = 'arrows'
TAGS = 'step out, debug, origin, point'
STATUS = 'approved'


def draw():
    return Icon(arrow(270, y=9.7, long=15, wing=6.8), dot(12, 21, 1.8), sign=True)
