"""The axes of the other charts, and one area with a peak on each side."""
from softstone_icons.parts import *

LUCIDE = 'chart-area'
CATEGORY = 'media'
TAGS = 'graph, statistics, analytics, trend, volume'
STATUS = 'approved'


def draw():
    area = [(6.8, 11, 1.8), (11, 6, 1.8), (15.2, 10.2, 1.8), (21.8, 2.8, 0), (21.8, 17.6, 2), (6.8, 17.6, 1.6)]
    white = blunt(grow(area, -LINE), 3, .7, .8)
    return Icon(line((2.5, 2), (2.5, 21.5, 4), (22, 21.5)), body(blunt(area, 3, 2.6, 1.2), white=white), sign=True)
