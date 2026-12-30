"""A long and a short bar that end at one guide: `align-start-vertical` in the mirror."""
from softstone_icons.parts import *

LUCIDE = 'align-end-vertical'
CATEGORY = 'layout'
TAGS = 'align right, objects, edge, arrange'
STATUS = 'approved'


def draw():
    return Icon(
        line((21.5, 1), (21.5, 23), filled=((21.1, 1), (21.1, 23)), heavy=2.8),
        body(box(1.5, 3, 18, 10.5, 2.4)), body(box(7.5, 13.5, 18, 21, 2.4, 2.4, 2.4, 3.4)),
    )
