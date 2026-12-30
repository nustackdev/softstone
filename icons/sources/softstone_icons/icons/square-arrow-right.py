"""A small arrow in a plain sheet, the arrow of `circle-arrow-right`."""
from softstone_icons.parts import *

LUCIDE = 'square-arrow-right'
CATEGORY = 'status'
TAGS = 'next, continue, forward, go'
STATUS = 'approved'
ALLOWED = {'thick': 'the shaft and both wings of a small head meet in one tip'}


def draw():
    return Icon(square(), arrow(0, 12, 12, 9.8, 4.4, 1.5))
