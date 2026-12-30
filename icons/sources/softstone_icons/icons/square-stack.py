"""A sheet and the edges of two behind it, as in `copy`."""
from softstone_icons.parts import *

LUCIDE = 'square-stack'
CATEGORY = 'status'
TAGS = 'layers, copies, pile, duplicate'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(10.5, 10.5, 22.5, 22.5, 3, 3, 4.6, 3)),
        line((7, 17.5), (7, 7, 4), (17.5, 7)), line((2.5, 13), (2.5, 2.5, 4), (13, 2.5)),
    )
