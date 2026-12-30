"""The x of softstone display, and a small 2 below its foot."""
from softstone_icons.parts import *

LUCIDE = 'subscript'
CATEGORY = 'writing'
TAGS = 'index, below, small, formula'
STATUS = 'approved'


def draw():
    return Icon(
        line((2.1, 1.6), (12.1, 16.2), heavy=2.5), line((12.1, 1.6), (2.1, 16.2), heavy=2.5),
        clear(box(-3, -1.4, 14, 3, 0)), clear(box(-3, 14.8, 14, 19.2, 0)),
        line((16.4, 13.8), (21, 13.8, 2.7), (21, 16.7, 1.5), (14.6, 22.4), heavy=2.3),
        line((15.9, 21.0), (22.2, 21.0), heavy=2.3),
        clear(box(13.6, 22.0, 24, 24.0, 0)), clear(box(13.2, 17.6, 15.6, 24.0, 0)),
        sign=True,
    )
