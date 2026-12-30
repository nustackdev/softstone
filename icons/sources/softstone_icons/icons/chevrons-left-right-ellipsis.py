"""Two small chevrons back to back, three dots between them."""
from softstone_icons.parts import *

LUCIDE = 'chevrons-left-right-ellipsis'
CATEGORY = 'signs'
TAGS = 'more, code, width, connection, network'
STATUS = 'approved'


def draw():
    return Icon(
        chevron(180, x=4.3, w=5, h=11.4, bend=2.4), [dot(x, 12) for x in (7.8, 12, 16.2)],
        chevron(0, x=19.7, w=5, h=11.4, bend=2.4), sign=True,
    )
