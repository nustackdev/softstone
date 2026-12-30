"""A long and a short bar that hang from one guide: `align-start-vertical` on its side."""
from softstone_icons.parts import *

LUCIDE = 'align-start-horizontal'
CATEGORY = 'layout'
TAGS = 'align top, objects, edge, arrange'
STATUS = 'approved'


def draw():
    return Icon(
        line((1, 2.5), (23, 2.5), filled=((1, 2.9), (23, 2.9)), heavy=2.8),
        body(box(3, 6, 10.5, 22.5, 2.4)), body(box(13.5, 6, 21, 16.5, 2.4, 2.4, 3.4, 2.4)),
    )
