"""A covered plate on an open hand."""
from softstone_icons.parts import *

LUCIDE = 'hand-platter'
CATEGORY = 'people'
TAGS = 'serve, waiter, restaurant, food, dinner'
STATUS = 'approved'


def draw():
    return Icon(
        body([(1.2, 14.6, 1.2), (14.4, 14.6, 1.8), (15.2, 16.8, .8), (20, 13.2, 1.8), (23.2, 17.2, 1.8),
              (17.4, 22.8, 3),
              (1.2, 22.8, 1.2)]),
        body(box(4.4, 2.8, 19.6, 11.4, (6.6, 6.6), (6.6, 6.6), 0, 0)), line((2.2, 10.8), (21.8, 10.8), ink=True),
        line((12, 1), (12, 4), ink=True),
    )
