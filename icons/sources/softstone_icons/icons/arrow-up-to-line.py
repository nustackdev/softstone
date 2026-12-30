"""An arrow that runs up to a line."""
from softstone_icons.parts import *

LUCIDE = 'arrow-up-to-line'
CATEGORY = 'arrows'
TAGS = 'top, start, scroll to top, collapse'
STATUS = 'approved'


def draw():
    return Icon(arrow(270, x=12, y=14.25, long=15.7, wing=6.8), line((3.5, 2.5), (20.5, 2.5)), sign=True)
