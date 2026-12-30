"""Two equal bars over the whole width."""
from softstone_icons.parts import *

LUCIDE = 'stretch-horizontal'
CATEGORY = 'layout'
TAGS = 'fill, full width, align, rows'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 3, 22.5, 10.5, 2.8, 2.8, 3.6, 2.8)),
        body(box(1.5, 13.5, 22.5, 21, 2.8, 2.8, 3.6, 2.8)),
    )
