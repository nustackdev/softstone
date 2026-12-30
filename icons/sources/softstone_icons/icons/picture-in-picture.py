"""The two screens of picture-in-picture-2, and an arrow from the upper left corner to the small one. Outlined,
the large screen is open there. Filled, it stays whole and the arrow is white in it."""
from softstone_icons.parts import *

LUCIDE = 'picture-in-picture'
CATEGORY = 'layout'
TAGS = 'video, float, minimise, small window'
STATUS = 'approved'
ALLOWED = {'thick': 'the shaft and both wings of a small head meet in one tip'}


def draw():
    return Icon(
        body(box(1.5, 3, 21, 18.5)), opening(box(-1, -1, 11.6, 12.2, 0)), clear(box(10.4, 10.9, 26, 26, 4.4, 0, 0, 0)),
        body(box(12, 12.5, 22.5, 21, 2.4, 2.4, 4, 2.4)),
        line((2.9, 3.6), (8.2, 8.9), filled=((4.4, 5.4), (8.2, 9.2))),
        line((8.8, 4.2), (8.8, 9.5, 1.2), (3.5, 9.5), filled=((8.8, 4.8), (8.8, 9.8, 1.2), (3.8, 9.8))),
    )
