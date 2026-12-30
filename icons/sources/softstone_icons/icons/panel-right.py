"""A plain sheet with a narrow column on the right. The bend is small enough to leave that column a foot."""
from softstone_icons.parts import *

LUCIDE = 'panel-right'
CATEGORY = 'layout'
TAGS = 'sidebar, inspector, details, drawer'
STATUS = 'approved'


def draw():
    return Icon(square((5, 4.4)), line((15.5, 2.5), (15.5, 21.5)))
