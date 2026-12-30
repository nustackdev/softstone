"""The bars of chart-column-big, each made of two parts."""
from softstone_icons.parts import *

LUCIDE = 'chart-column-stacked'
CATEGORY = 'media'
TAGS = 'bars, statistics, share, parts, compare'
STATUS = 'approved'


def draw():
    return Icon(
        line((2.5, 2), (2.5, 21.5, 4), (22, 21.5)), body(box(6, 7.5, 12, 18, 1.8)), body(box(15, 3, 21, 18, 1.8)),
        line((7, 12.75), (11, 12.75)), line((16, 9), (20, 9)), sign=True,
    )
