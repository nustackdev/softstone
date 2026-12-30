"""A tall block between two lower wings, two windows and an open door."""
from softstone_icons.parts import *

LUCIDE = 'building-2'
CATEGORY = 'things'
TAGS = 'office, company, headquarters, city'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1, 11.6, 8, 22.7, 2.4, 0, 0, 1.6)), body(box(16, 7.2, 23, 22.7, 0, 2.4, 1.6, 0)),
        clear(box(5, 1.3, 19, 24, 4, 4, 0, 0)),
        body(box(5, 1.3, 19, 22.7, 4, 4, .3, .3)),
        line((9.4, 6.6), (14.6, 6.6)), line((9.4, 11.2), (14.6, 11.2)),
        line((9.6, 22.7), (9.6, 16.8, 1.8), (14.4, 16.8, 1.8), (14.4, 22.7)),
        opening(box(10.6, 20, 13.4, 24, 0)),
    )
