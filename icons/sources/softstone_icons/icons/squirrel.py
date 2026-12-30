"""A sitting body with one ear, in front of a tail as large as itself."""
from softstone_icons.parts import *

LUCIDE = 'squirrel'
CATEGORY = 'life'
TAGS = 'animal, rodent, nut, forest, tail'
STATUS = 'approved'


def draw():
    return Icon(
        body([(10, 22.8, 2), (3, 22.8, (5, 5)), (5, 14, 2.6), (1, 11, 2.6), (1, 1.2, (6, 5)), (12.4, 1.2, (5.4, 5.6)),
              (12, 13, 4)]),
        over(body([(8.4, 22.8, 2), (8.4, 14.2, (5, 4)), (13.8, 11.3, 1.4), (14, 7.6, 1.8), (15.6, 3.6, 1),
                   (18.8, 6.8, 1.6),
                   (23, 8.4, (2.4, 2.6)), (23, 15.8, 2.6), (19.4, 16.4, .9), (22.6, 22.8, (4, 1.8))])),
        dot(18.4, 11.8, 1.08),
    )
