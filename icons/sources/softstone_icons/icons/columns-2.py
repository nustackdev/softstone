"""A plain sheet in two halves."""
from softstone_icons.parts import *

LUCIDE = 'columns-2'
CATEGORY = 'layout'
TAGS = 'split, side by side, two, layout'
STATUS = 'approved'


def draw():
    return Icon(square(), line((12, 2.5), (12, 21.5)))
