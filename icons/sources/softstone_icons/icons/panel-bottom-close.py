"""The sheet of panel-bottom, and a chevron that points to the bar."""
from softstone_icons.parts import *

LUCIDE = 'panel-bottom-close'
CATEGORY = 'layout'
TAGS = 'hide terminal, collapse, fold, console'
STATUS = 'approved'


def draw():
    return Icon(square((4.4, 5)), line((2.5, 15.5), (21.5, 15.5)), chevron(90, 12, 8.6, 3.8, 7.6, 1.8))
