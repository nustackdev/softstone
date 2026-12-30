"""A long and a short bar that start at one guide."""
from softstone_icons.parts import *

LUCIDE = 'align-start-vertical'
CATEGORY = 'layout'
TAGS = 'align left, objects, edge, arrange'
STATUS = 'approved'


def draw():
    return Icon(
        line((2.5, 1), (2.5, 23), filled=((2.9, 1), (2.9, 23)), heavy=2.8),
        body(box(6, 3, 22.5, 10.5, 2.4)), body(box(6, 13.5, 16.5, 21, 2.4, 2.4, 3.4, 2.4)),
    )
