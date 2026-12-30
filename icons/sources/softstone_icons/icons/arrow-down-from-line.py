"""An arrow that leaves a line and runs down."""
from softstone_icons.parts import *

LUCIDE = 'arrow-down-from-line'
CATEGORY = 'arrows'
TAGS = 'expand, pull down, unfold'
STATUS = 'approved'


def draw():
    return Icon(arrow(90, x=12, y=13.75, long=16.1, wing=6.8), line((3.5, 2.5), (20.5, 2.5)), sign=True)
