"""A small arrow in a round body."""
from softstone_icons.parts import *

LUCIDE = 'circle-arrow-right'
CATEGORY = 'status'
TAGS = 'next, continue, forward, go'
STATUS = 'approved'
ALLOWED = {'thick': 'the shaft and both wings of a small head meet in one tip'}


def draw():
    return Icon(circle(), arrow(0, 12, 12, 9.8, 4.4, 1.5))
