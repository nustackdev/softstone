"""A body, paper in at the top and out at the bottom. When filled white lines keep the three apart."""
from softstone_icons.parts import *

LUCIDE = 'printer'
CATEGORY = 'media'
TAGS = 'print, paper, copy, output'
STATUS = 'approved'


def draw():
    sheet = box(6, 13, 18, 22.5, .8, .8, 3, 3)
    return Icon(
        body(box(6, 1.5, 18, 9, 1.8, 1.8, .3, .3)),
        clear(box(1, 7.5, 23, 24, 0)),
        body(box(1.5, 7, 22.5, 18, FIRM, FIRM, 2.2, 2.2)),
        clear(sheet), body(sheet),
        seam((6, 6), (18, 6)), seam((5, 18), (5, 12, 1.4), (19, 12, 1.4), (19, 18)),
    )
