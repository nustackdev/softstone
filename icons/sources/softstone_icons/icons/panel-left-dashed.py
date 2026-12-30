"""panel-left with a dashed divider. The dashes are those of square-dashed, 3 apart: whole pixels at 16."""
from softstone_icons.parts import *

LUCIDE = 'panel-left-dashed'
CATEGORY = 'layout'
TAGS = 'sidebar, hidden, preview, drawer'
STATUS = 'approved'


def draw():
    return Icon(square(), [line((8.5, a), (8.5, b)) for a, b in ((2.5, 6), (9, 15), (18, 21.5))])
