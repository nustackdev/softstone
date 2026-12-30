"""A tall body with a display, four keys and one long key."""
from softstone_icons.parts import *

LUCIDE = 'calculator'
CATEGORY = 'life'
TAGS = 'math, sum, count, numbers'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(3, 1.3, 21, 22.7, FIRM, FIRM, 5, 5)),
        line((7.2, 6.6), (16.8, 6.6)),
        [dot(x, y, 1.2) for x in (7.8, 12) for y in (12.4, 17.4)],
        line((16.2, 11.2), (16.2, 18.6)),
    )
