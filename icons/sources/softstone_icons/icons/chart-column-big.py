"""The axes of the other charts and two broad bars, their edges on whole pixels."""
from softstone_icons.parts import *

LUCIDE = 'chart-column-big'
CATEGORY = 'media'
TAGS = 'bars, statistics, report, compare'
STATUS = 'approved'


def draw():
    bars = [body(box(x, y, x + 6, 18, 1.8)) for x, y in ((6, 7.5), (15, 3))]
    return Icon(line((2.5, 2), (2.5, 21.5, 4), (22, 21.5)), bars, sign=True)
