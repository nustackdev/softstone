"""A low board: four keys above, the long one between two below."""
from softstone_icons.parts import *

LUCIDE = 'keyboard'
CATEGORY = 'code'
TAGS = 'keys, type, input, shortcut'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 4.5, 22.5, 19.5, FIRM, FIRM, 4, 4)),
        [dot(x, 9.7, 1.1) for x in (6.4, 10.13, 13.87, 17.6)],
        dot(6.4, 14.4, 1.1),
        dot(17.6, 14.4, 1.1),
        line((9.2, 14.4), (14.8, 14.4)),
    )
