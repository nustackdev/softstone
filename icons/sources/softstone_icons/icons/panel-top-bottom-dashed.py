"""The dashed dividers of panel-top-dashed and panel-bottom-dashed in one sheet."""
from softstone_icons.parts import *

LUCIDE = 'panel-top-bottom-dashed'
CATEGORY = 'layout'
TAGS = 'header, footer, rows, preview'
STATUS = 'approved'


def draw():
    dashes = [line((a, y), (b, y)) for y in (8.5, 15.5) for a, b in ((2.5, 6), (9, 15), (18, 21.5))]
    return Icon(square((4.4, 5)), dashes)
