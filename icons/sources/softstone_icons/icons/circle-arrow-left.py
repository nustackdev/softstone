"""A small arrow in a round body, the arrow of `circle-arrow-right` turned."""
from softstone_icons.parts import *

LUCIDE = 'circle-arrow-left'
CATEGORY = 'status'
TAGS = 'back, previous, return, go'
STATUS = 'approved'
ALLOWED = {'thick': 'the shaft and both wings of a small head meet in one tip'}


def draw():
    return Icon(circle(), arrow(180, 12, 12, 9.8, 4.4, 1.5))
