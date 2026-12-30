"""Off: the upper part leans on the slash, so the wheel stays whole. The white runs along the lower side only."""
from softstone_icons.parts import *

LUCIDE = 'mouse-off'
CATEGORY = 'layout'
TAGS = 'no mouse, disabled, device, disconnected'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(4.3, 1.2, 19.7, 22.8, (9.6, 7.7), (7.7, 9.6), (9.6, 7.7), (7.7, 9.6))), line((12.5, 4.8), (12.5, 7.8)),
        clear([(0, 0), (24, 24), (22.1, 25.9), (-1.9, 1.9)]),
        line((2.6, 2.6), (21.4, 21.4), ink=True),
    )
