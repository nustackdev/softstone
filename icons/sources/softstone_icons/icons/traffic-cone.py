"""A cone with two bands on a flat foot."""
from softstone_icons.parts import *

LUCIDE = 'traffic-cone'
CATEGORY = 'things'
TAGS = 'construction, roadwork, warning, under maintenance'
STATUS = 'approved'


def draw():
    return Icon(
        body([(4.1, 22.6, .3), (9.6, 1.3, 1.6), (14.4, 1.3, 1.6), (19.9, 22.6, .3)]),
        line((8.6, 8.9), (15.4, 8.9)), line((6.8, 14.8), (17.2, 14.8)),
        line((1.4, 21.6), (22.6, 21.6), ink=True),
    )
