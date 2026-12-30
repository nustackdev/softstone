"""An arrow that runs down to a dot."""
from softstone_icons.parts import *

LUCIDE = 'arrow-down-to-dot'
CATEGORY = 'arrows'
TAGS = 'step into, debug, target, point'
STATUS = 'approved'


def draw():
    return Icon(arrow(90, y=9.1, long=15, wing=6.8), dot(12, 21, 1.8), sign=True)
