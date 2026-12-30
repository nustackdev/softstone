"""An arrow that leaves a line and runs up."""
from softstone_icons.parts import *

LUCIDE = 'arrow-up-from-line'
CATEGORY = 'arrows'
TAGS = 'upload, raise, lift, expand'
STATUS = 'approved'


def draw():
    return Icon(arrow(270, x=12, y=10.25, long=16.1, wing=6.8), line((3.5, 21.5), (20.5, 21.5)), sign=True)
