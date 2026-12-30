"""The list-end upside down: three rows, and an arrow that goes up to the first place."""
from softstone_icons.parts import *

LUCIDE = 'list-start'
CATEGORY = 'signs'
TAGS = 'prepend, add first, play next, queue'
STATUS = 'approved'


def draw():
    return Icon(
        [line((2.5, y), (x, y), heavy=2.4) for y, x in ((6, 8.4), (13, 14), (20, 14))],
        line((21, 21), (21, 6, 5), (12.6, 6), heavy=2.4), line((16, 10), (12, 6, 2.4), (16, 2), heavy=2.4),
        sign=True,
    )
