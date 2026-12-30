"""A keep with battlements behind a wall with its gate."""
from softstone_icons.parts import *

LUCIDE = 'castle'
CATEGORY = 'things'
TAGS = 'fortress, tower, medieval, history'
STATUS = 'approved'


def draw():
    return Icon(
        [line((x, 1.6), (x, 6), ink=True, heavy=2.6) for x in (7.2, 12, 16.8)],
        [line((x, 7.4), (x, 12), ink=True) for x in (2.5, 21.5)],
        body(box(6.2, 4.6, 17.8, 14, .3, .3, 0, 0)), clear(box(1.5, 11, 22.5, 24, 0)),
        body(box(1.5, 11, 22.5, 22.7, .3, .3, 1.6, 1.6)),
        line((8.8, 22.7), (8.8, 15.8, 2.8), (15.2, 15.8, 2.8), (15.2, 22.7)),
        opening(box(9.8, 20, 14.2, 24, 0)),
    )
