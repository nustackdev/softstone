"""A plain sheet in four cells."""
from softstone_icons.parts import *

LUCIDE = 'grid-2x2'
CATEGORY = 'layout'
TAGS = 'table, cells, quarters, layout'
STATUS = 'approved'


def draw():
    return Icon(square(), line((12, 2.5), (12, 21.5)), line((2.5, 12), (21.5, 12)))
