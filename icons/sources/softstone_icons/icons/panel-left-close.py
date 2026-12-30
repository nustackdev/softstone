"""The sheet of panel-left, and a chevron that points to the column."""
from softstone_icons.parts import *

LUCIDE = 'panel-left-close'
CATEGORY = 'layout'
TAGS = 'hide sidebar, collapse, fold, navigation'
STATUS = 'approved'


def draw():
    return Icon(square(), line((8.5, 2.5), (8.5, 21.5)), chevron(180, 15.4, 12, 3.8, 7.6, 1.8))
