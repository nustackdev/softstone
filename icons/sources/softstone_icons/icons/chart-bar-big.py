"""The axes of the other charts and two broad bars that lie, their edges on whole pixels."""
from softstone_icons.parts import *

LUCIDE = 'chart-bar-big'
CATEGORY = 'media'
TAGS = 'bars, statistics, report, compare'
STATUS = 'approved'


def draw():
    bars = [body(box(6, y, x, y + 6, 1.8)) for y, x in ((3, 21), (12, 16.5))]
    return Icon(line((2.5, 2), (2.5, 21.5, 4), (22, 21.5)), bars, sign=True)
