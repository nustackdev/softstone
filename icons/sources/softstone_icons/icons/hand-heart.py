"""The hand of `hand-helping` under a small heart."""
from softstone_icons.parts import *

LUCIDE = 'hand-heart'
CATEGORY = 'people'
TAGS = 'charity, care, love, volunteer, donate'
STATUS = 'approved'


def draw():
    return Icon(
        body([(1.2, 16.7, 1.2), (7.4, 11.1, 2.8), (17, 11.1, (3, 1.5)), (16.8, 13.2, 0.6),
              (20, 10.3, 1.9), (23.5, 14.5, 1.9), (16.6, 21.3, 3.2), (10.2, 20.8, 1.4), (7.8, 22.8, 1.2)]),
        line((10.4, 15.8), (16, 15.8, 2.6), (16, 12.4)),
        body(mirror([(12.6, 9.8, 1.6), (6.7, 5.4, (4, 1.6)), (6.7, 1.2, (2.2, 2.2)), (10.4, 1, (1.6, 1.6)),
                     (12.6, 2.6, .5)],
                    12.6)),
    )
