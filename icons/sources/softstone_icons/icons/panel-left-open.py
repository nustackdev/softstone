"""The sheet of panel-left, and a chevron that points away from the column."""
from softstone_icons.parts import *

LUCIDE = 'panel-left-open'
CATEGORY = 'layout'
TAGS = 'show sidebar, expand, unfold, navigation'
STATUS = 'approved'


def draw():
    return Icon(square(), line((8.5, 2.5), (8.5, 21.5)), chevron(0, 15.4, 12, 3.8, 7.6, 1.8))
