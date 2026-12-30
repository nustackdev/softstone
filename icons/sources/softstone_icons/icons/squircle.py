"""Our round form, plain: the shape our curve draws. The true circle is `circle`."""
from softstone_icons.parts import *

LUCIDE = 'squircle'
CATEGORY = 'status'
TAGS = 'round, shape, empty, soft square'
STATUS = 'approved'


def draw():
    return Icon(circle())
