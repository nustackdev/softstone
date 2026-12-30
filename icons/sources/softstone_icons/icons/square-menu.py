"""The three lines of `menu` in a plain sheet."""
from softstone_icons.parts import *

LUCIDE = 'square-menu'
CATEGORY = 'status'
TAGS = 'navigation, hamburger, more, list'
STATUS = 'approved'


def draw():
    return Icon(square(), [minus_mark(y=y, r=4.6) for y in (7.4, 12, 16.6)])
