"""A high and a low bar, each at its own guide, with all the room between them."""
from softstone_icons.parts import *

LUCIDE = 'align-horizontal-space-between'
CATEGORY = 'layout'
TAGS = 'distribute, spread, justify, arrange'
STATUS = 'approved'


def draw():
    return Icon(
        line((2.5, 1), (2.5, 23)), line((21.5, 1), (21.5, 23)),
        body(box(1.5, 4.5, 9, 19.5, 0, 2.4, 2.4, 0)), body(box(15, 7, 22.5, 17, 2.4, 0, 0, 2.4)),
    )
