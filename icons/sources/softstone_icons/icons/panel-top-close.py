"""The sheet of panel-top, and a chevron that points to the bar."""
from softstone_icons.parts import *

LUCIDE = 'panel-top-close'
CATEGORY = 'layout'
TAGS = 'hide toolbar, collapse, fold, header'
STATUS = 'approved'


def draw():
    return Icon(square(), line((2.5, 8.5), (21.5, 8.5)), chevron(270, 12, 15.4, 3.8, 7.6, 1.8))
