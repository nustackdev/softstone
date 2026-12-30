"""The B of softstone display: two bowls on one stem, the upper one smaller."""
from softstone_icons.parts import *

LUCIDE = 'bold'
CATEGORY = 'writing'
TAGS = 'strong, heavy, font weight, format'
STATUS = 'approved'


def draw():
    return Icon(
        line((5.5, 11.6), (16.9, 11.6, (6.4, 3.8)), (16.9, 4, (3.8, 6.4)), (5.5, 4, .8), (5.5, 20, .8),
             (18.6, 20, (7, 4.2)), (18.6, 11.6, (4.2, 7)), (5.5, 11.6)),
        sign=True,
    )
