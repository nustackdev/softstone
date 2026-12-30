"""A screen on the box of a desktop computer."""
from softstone_icons.parts import *

LUCIDE = 'computer'
CATEGORY = 'media'
TAGS = 'pc, desktop, hardware, machine'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(4.5, 1.5, 19.5, 11.5, 3.4)), body(box(1.5, 13.5, 22.5, 22.5, 3)),
        line((5.5, 18), (8, 18)), line((11.5, 18), (18, 18)),
    )
