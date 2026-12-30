"""A plain sheet with a narrow column on the left."""
from softstone_icons.parts import *

LUCIDE = 'panel-left'
CATEGORY = 'layout'
TAGS = 'sidebar, navigation, drawer, layout'
STATUS = 'approved'


def draw():
    return Icon(square(), line((8.5, 2.5), (8.5, 21.5)))
