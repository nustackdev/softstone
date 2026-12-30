"""Two axes with a bend in the corner, three bars."""
from softstone_icons.parts import *

LUCIDE = 'chart-column'
CATEGORY = 'media'
TAGS = 'bars, statistics, report, analytics'
STATUS = 'approved'


def draw():
    return Icon(
        line((2.5, 2), (2.5, 21.5, 4), (22, 21.5)),
        line((8.2, 13), (8.2, 17.5)),
        line((13.4, 5), (13.4, 17.5)),
        line((18.6, 9.5), (18.6, 17.5)),
        sign=True,
    )
