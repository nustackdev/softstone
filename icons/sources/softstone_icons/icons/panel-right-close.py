"""The sheet of panel-right, and a chevron that points to the column."""
from softstone_icons.parts import *

LUCIDE = 'panel-right-close'
CATEGORY = 'layout'
TAGS = 'hide sidebar, collapse, fold, inspector'
STATUS = 'approved'


def draw():
    return Icon(square((5, 4.4)), line((15.5, 2.5), (15.5, 21.5)), chevron(0, 8.6, 12, 3.8, 7.6, 1.8))
