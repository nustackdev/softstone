"""A small screen in front of the lower right corner of a large one."""
from softstone_icons.parts import *

LUCIDE = 'picture-in-picture-2'
CATEGORY = 'layout'
TAGS = 'video, float, overlay, window'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 3, 21, 18.5)),
        clear(box(10, 10.5, 26, 26, 4.4, 0, 0, 0)),
        body(box(12, 12.5, 22.5, 21, 2.4, 2.4, 4, 2.4)),
    )
