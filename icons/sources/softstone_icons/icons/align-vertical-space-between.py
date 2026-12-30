"""A short and a long bar, each at its own guide, with all the room between them."""
from softstone_icons.parts import *

LUCIDE = 'align-vertical-space-between'
CATEGORY = 'layout'
TAGS = 'distribute, spread, justify, arrange'
STATUS = 'approved'


def draw():
    return Icon(
        line((1, 2.5), (23, 2.5)), line((1, 21.5), (23, 21.5)),
        body(box(7, 1.5, 17, 9, 0, 0, 2.4, 2.4)), body(box(4.5, 15, 19.5, 22.5, 2.4, 2.4, 0, 0)),
    )
