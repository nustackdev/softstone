"""The axes of the other charts and three bars that go up in even steps."""
from softstone_icons.parts import *

LUCIDE = 'chart-column-increasing'
CATEGORY = 'media'
TAGS = 'bars, statistics, rising, growth, progress'
STATUS = 'approved'


def draw():
    bars = [line((x, y), (x, 17.5)) for x, y in ((8.2, 13), (13.4, 9), (18.6, 5))]
    return Icon(line((2.5, 2), (2.5, 21.5, 4), (22, 21.5)), bars, sign=True)
