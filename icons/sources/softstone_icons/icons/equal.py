"""Two level lines."""
from softstone_icons.parts import *

LUCIDE = 'equal'
CATEGORY = 'signs'
TAGS = 'same, equals, result, formula'
STATUS = 'approved'


def draw():
    return Icon([line((4.5, y), (19.5, y)) for y in (8.5, 15.5)], sign=True)
