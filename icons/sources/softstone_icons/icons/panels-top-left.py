"""A plain sheet with a bar above and a narrow column below it."""
from softstone_icons.parts import *

LUCIDE = 'panels-top-left'
CATEGORY = 'layout'
TAGS = 'header, sidebar, app, page'
STATUS = 'approved'


def draw():
    return Icon(square(), line((2.5, 8.5), (21.5, 8.5)), line((8.5, 8.5), (8.5, 21.5)))
