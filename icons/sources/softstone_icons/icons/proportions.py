"""A wide screen, and in its lower left corner two smaller ones, wide and tall."""
from softstone_icons.parts import *

LUCIDE = 'proportions'
CATEGORY = 'layout'
TAGS = 'aspect ratio, screen size, resize, format'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 3, 22.5, 21, FIRM, FIRM, (5, 3.9), FIRM)),
        line((2.5, 9.5), (16, 9.5, 2), (16, 20)),
        line((10, 9.5), (10, 20)),
    )
