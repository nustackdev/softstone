"""panel-top with the dashed divider of panel-left-dashed, turned."""
from softstone_icons.parts import *

LUCIDE = 'panel-top-dashed'
CATEGORY = 'layout'
TAGS = 'header, toolbar, hidden, preview'
STATUS = 'approved'


def draw():
    return Icon(square(), [line((a, 8.5), (b, 8.5)) for a, b in ((2.5, 6), (9, 15), (18, 21.5))])
