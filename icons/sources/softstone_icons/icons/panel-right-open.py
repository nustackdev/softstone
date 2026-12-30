"""The sheet of panel-right, and a chevron that points away from the column."""
from softstone_icons.parts import *

LUCIDE = 'panel-right-open'
CATEGORY = 'layout'
TAGS = 'show sidebar, expand, unfold, inspector'
STATUS = 'approved'


def draw():
    return Icon(square((5, 4.4)), line((15.5, 2.5), (15.5, 21.5)), chevron(180, 8.6, 12, 3.8, 7.6, 1.8))
