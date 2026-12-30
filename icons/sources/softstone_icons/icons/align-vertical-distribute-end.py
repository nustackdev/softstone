"""A short and a long bar, each stands on its own guide."""
from softstone_icons.parts import *

LUCIDE = 'align-vertical-distribute-end'
CATEGORY = 'layout'
TAGS = 'distribute bottom, spread, even, arrange'
STATUS = 'approved'


def draw():
    return Icon(
        line((1, 9.5), (23, 9.5)), line((1, 20), (23, 20)),
        body(box(7, 3, 17, 10.5, 2.4, 2.4, 0, 0)), body(box(4.5, 13.5, 19.5, 21, 2.4, 2.4, 0, 0)),
    )
