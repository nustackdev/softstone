"""A small slanted arrow in a plain sheet, as large as its x."""
from softstone_icons.parts import *

LUCIDE = 'square-arrow-down-right'
CATEGORY = 'status'
TAGS = 'corner, move, expand, direction'
STATUS = 'approved'
ALLOWED = {'thick': 'the shaft and both wings of a small head meet in one tip'}


def draw():
    return Icon(square(), arrow(45, 12, 12, 10.8, 4.6, 1.5))
