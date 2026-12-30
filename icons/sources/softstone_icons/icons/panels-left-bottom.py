"""A plain sheet with a narrow column on the left and a low bar beside it."""
from softstone_icons.parts import *

LUCIDE = 'panels-left-bottom'
CATEGORY = 'layout'
TAGS = 'sidebar, terminal, editor, app'
STATUS = 'approved'


def draw():
    return Icon(square((4.4, 5)), line((8.5, 2.5), (8.5, 21.5)), line((8.5, 15.5), (21.5, 15.5)))
