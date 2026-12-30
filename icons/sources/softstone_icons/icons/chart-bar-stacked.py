"""The bars of chart-bar-big, each made of two parts."""
from softstone_icons.parts import *

LUCIDE = 'chart-bar-stacked'
CATEGORY = 'media'
TAGS = 'bars, statistics, share, parts, compare'
STATUS = 'approved'


def draw():
    return Icon(
        line((2.5, 2), (2.5, 21.5, 4), (22, 21.5)), body(box(6, 3, 21, 9, 1.8)), body(box(6, 12, 16.5, 18, 1.8)),
        line((15, 4), (15, 8)), line((11.25, 13), (11.25, 17)), sign=True,
    )
