"""Two axes with a bend in the corner, one line."""
from softstone_icons.parts import *

LUCIDE = 'chart-line'
CATEGORY = 'media'
TAGS = 'graph, trend, statistics, analytics'
STATUS = 'approved'


def draw():
    return Icon(
        line((2.5, 2), (2.5, 21.5, 4), (22, 21.5)),
        line((7, 15.6), (11.6, 9.4, 1.6), (15.2, 13, 1.6), (21, 5.4)),
        sign=True,
    )
