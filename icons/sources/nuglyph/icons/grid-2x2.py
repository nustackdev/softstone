"""A plain sheet in four cells."""
from nuglyph.parts import *

LUCIDE = 'grid-2x2'
CATEGORY = 'layout'
TAGS = 'table, cells, quarters, layout'
STATUS = 'approved'


def draw():
    return Icon(square(6), line((12, 2.5), (12, 21.5)), line((2.5, 12), (21.5, 12)))
