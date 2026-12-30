"""stretch-horizontal, turned: two equal bars over the whole height."""
from softstone_icons.parts import *

LUCIDE = 'stretch-vertical'
CATEGORY = 'layout'
TAGS = 'fill, full height, align, columns'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(3, 1.5, 10.5, 22.5, 2.8, 2.8, 3.6, 2.8)),
        body(box(13.5, 1.5, 21, 22.5, 2.8, 2.8, 3.6, 2.8)),
    )
