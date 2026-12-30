"""A plain sheet with a low bar below: panel-right, turned. The bend is small enough to leave that bar a side."""
from softstone_icons.parts import *

LUCIDE = 'panel-bottom'
CATEGORY = 'layout'
TAGS = 'footer, terminal, console, drawer'
STATUS = 'approved'


def draw():
    return Icon(square((4.4, 5)), line((2.5, 15.5), (21.5, 15.5)))
