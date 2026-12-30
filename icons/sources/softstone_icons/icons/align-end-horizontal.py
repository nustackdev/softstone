"""A long and a short bar that stand on one guide: `align-start-horizontal` upside down."""
from softstone_icons.parts import *

LUCIDE = 'align-end-horizontal'
CATEGORY = 'layout'
TAGS = 'align bottom, objects, edge, arrange'
STATUS = 'approved'


def draw():
    return Icon(
        line((1, 21.5), (23, 21.5), filled=((1, 21.1), (23, 21.1)), heavy=2.8),
        body(box(3, 1.5, 10.5, 18, 2.4)), body(box(13.5, 7.5, 21, 18, 2.4, 3.4, 2.4, 2.4)),
    )
