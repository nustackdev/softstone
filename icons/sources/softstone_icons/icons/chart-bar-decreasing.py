"""The axes of the other charts and three bars that lie, each shorter than the one above."""
from softstone_icons.parts import *

LUCIDE = 'chart-bar-decreasing'
CATEGORY = 'media'
TAGS = 'bars, statistics, ranking, funnel, falling'
STATUS = 'approved'


def draw():
    bars = [line((7.5, y), (x, y)) for y, x in ((5, 20.5), (10.7, 16.5), (16.4, 12.5))]
    return Icon(line((2.5, 2), (2.5, 21.5, 4), (22, 21.5)), bars, sign=True)
