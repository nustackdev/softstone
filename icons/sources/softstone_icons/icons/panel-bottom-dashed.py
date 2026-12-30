"""panel-bottom with the dashed divider of panel-left-dashed, turned."""
from softstone_icons.parts import *

LUCIDE = 'panel-bottom-dashed'
CATEGORY = 'layout'
TAGS = 'footer, terminal, hidden, preview'
STATUS = 'approved'


def draw():
    return Icon(square((4.4, 5)), [line((a, 15.5), (b, 15.5)) for a, b in ((2.5, 6), (9, 15), (18, 21.5))])
