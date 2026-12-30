"""A short and a long bar, packed under a guide."""
from softstone_icons.parts import *

LUCIDE = 'align-vertical-justify-start'
CATEGORY = 'layout'
TAGS = 'pack top, flex start, distribute, arrange'
STATUS = 'approved'


def draw():
    return Icon(
        line((1, 2.5), (23, 2.5), filled=((1, 2.9), (23, 2.9)), heavy=2.8),
        body(box(7, 6, 17, 13, 2.4)), body(box(4.5, 15.5, 19.5, 22.5, 2.4)),
    )
