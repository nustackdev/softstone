"""The monitor of screen-share, with an x in its open corner."""
from softstone_icons.parts import *

LUCIDE = 'screen-share-off'
CATEGORY = 'media'
TAGS = 'stop sharing, present, broadcast, screen'
STATUS = 'approved'


def draw():
    marks = x_mark(18.6, 5.4, 3)
    for mark in marks:
        mark.more.update(ink=True, heavy=2.4)
    return Icon(
        body(box(1.5, 3, 22.5, 17.5, FIRM, FIRM, 3, FIRM)),
        line((12, 16.5), (12, 21.5), ink=True), line((7.5, 21.5), (16.5, 21.5)),
        clear(box(12.6, 0, 25, 11.4, 0, 0, 0, 3)), marks,
    )
