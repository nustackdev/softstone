"""Three rows, and an arrow that comes down to the last place. All of it is 2.4 when filled, or the head clots."""
from softstone_icons.parts import *

LUCIDE = 'list-end'
CATEGORY = 'signs'
TAGS = 'append, add last, play last, queue'
STATUS = 'approved'


def draw():
    return Icon(
        [line((2.5, y), (x, y), heavy=2.4) for y, x in ((4, 14), (11, 14), (18, 8.4))],
        line((21, 3), (21, 18, 5), (12.6, 18), heavy=2.4), line((16, 14), (12, 18, 2.4), (16, 22), heavy=2.4),
        sign=True,
    )
