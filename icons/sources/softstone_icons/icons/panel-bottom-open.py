"""The sheet of panel-bottom, and a chevron that points away from the bar."""
from softstone_icons.parts import *

LUCIDE = 'panel-bottom-open'
CATEGORY = 'layout'
TAGS = 'show terminal, expand, unfold, console'
STATUS = 'approved'


def draw():
    return Icon(square((4.4, 5)), line((2.5, 15.5), (21.5, 15.5)), chevron(270, 12, 8.6, 3.8, 7.6, 1.8))
