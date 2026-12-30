"""panel-right with the dashed divider of panel-left-dashed."""
from softstone_icons.parts import *

LUCIDE = 'panel-right-dashed'
CATEGORY = 'layout'
TAGS = 'sidebar, inspector, hidden, preview'
STATUS = 'approved'


def draw():
    return Icon(square((5, 4.4)), [line((15.5, a), (15.5, b)) for a, b in ((2.5, 6), (9, 15), (18, 21.5))])
