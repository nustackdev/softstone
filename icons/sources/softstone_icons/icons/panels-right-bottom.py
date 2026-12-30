"""A plain sheet with a narrow column on the right and a low bar beside it."""
from softstone_icons.parts import *

LUCIDE = 'panels-right-bottom'
CATEGORY = 'layout'
TAGS = 'inspector, terminal, editor, app'
STATUS = 'approved'


def draw():
    return Icon(square((5, 4.4)), line((15.5, 2.5), (15.5, 21.5)), line((2.5, 15.5), (15.5, 15.5)))
