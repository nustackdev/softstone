"""The sheet of panel-top, and a chevron that points away from the bar."""
from softstone_icons.parts import *

LUCIDE = 'panel-top-open'
CATEGORY = 'layout'
TAGS = 'show toolbar, expand, unfold, header'
STATUS = 'approved'


def draw():
    return Icon(square(), line((2.5, 8.5), (21.5, 8.5)), chevron(90, 12, 15.4, 3.8, 7.6, 1.8))
