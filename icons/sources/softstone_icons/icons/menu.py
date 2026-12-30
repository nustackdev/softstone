"""Three lines."""
from softstone_icons.parts import *

LUCIDE = 'menu'
CATEGORY = 'signs'
TAGS = 'navigation, hamburger, more'
STATUS = 'approved'


def draw():
    return Icon([line((3, y), (21, y)) for y in (5.5, 12, 18.5)], sign=True)
