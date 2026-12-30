"""An arrow that runs down to a line."""
from softstone_icons.parts import *

LUCIDE = 'arrow-down-to-line'
CATEGORY = 'arrows'
TAGS = 'bottom, end, save, collapse'
STATUS = 'approved'


def draw():
    return Icon(arrow(90, x=12, y=9.75, long=15.7, wing=6.8), line((3.5, 21.5), (20.5, 21.5)), sign=True)
