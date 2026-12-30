"""The axes of the other charts and one line in soft waves."""
from softstone_icons.parts import *

LUCIDE = 'chart-spline'
CATEGORY = 'media'
TAGS = 'curve, smooth, statistics, trend, wave'
STATUS = 'approved'


def draw():
    way = line((6.9, 16.9), (9.2, 8.2, (5.5, 1.8)), (12.8, 8.2, (1.8, 2.4)),
               (14.6, 12.9, (2.4, 1.7)), (18, 12.9, (1.7, 6)), (21.5, 3.2))
    return Icon(line((2.5, 2), (2.5, 21.5, 4), (22, 21.5)), way, sign=True)
