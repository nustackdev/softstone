"""A plain sheet in two halves, one above the other."""
from softstone_icons.parts import *

LUCIDE = 'rows-2'
CATEGORY = 'layout'
TAGS = 'split, two, stacked, horizontal'
STATUS = 'approved'


def draw():
    return Icon(square(), line((2.5, 12), (21.5, 12)))
