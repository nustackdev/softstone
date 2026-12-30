"""A short and a long bar, packed on top of a guide."""
from softstone_icons.parts import *

LUCIDE = 'align-vertical-justify-end'
CATEGORY = 'layout'
TAGS = 'pack bottom, flex end, distribute, arrange'
STATUS = 'approved'


def draw():
    return Icon(
        line((1, 21.5), (23, 21.5), filled=((1, 21.1), (23, 21.1)), heavy=2.8),
        body(box(7, 1.5, 17, 8.5, 2.4)), body(box(4.5, 11, 19.5, 18, 2.4)),
    )
