"""The dashed dividers of panel-left-dashed and panel-right-dashed in one sheet."""
from softstone_icons.parts import *

LUCIDE = 'panel-left-right-dashed'
CATEGORY = 'layout'
TAGS = 'sidebars, columns, margins, preview'
STATUS = 'approved'


def draw():
    dashes = [line((x, a), (x, b)) for x in (8.5, 15.5) for a, b in ((2.5, 6), (9, 15), (18, 21.5))]
    return Icon(square((5, 4.4)), dashes)
