"""An arrow that runs right to an upright line."""
from softstone_icons.parts import *

LUCIDE = 'arrow-right-to-line'
CATEGORY = 'arrows'
TAGS = 'tab, end, last, indent'
STATUS = 'approved'


def draw():
    return Icon(arrow(0, x=9.75, y=12, long=15.7, wing=6.8), line((21.5, 3.5), (21.5, 20.5)), sign=True)
