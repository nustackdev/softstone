"""A tile that lies on two others."""
from softstone_icons.parts import *

LUCIDE = 'bring-to-front'
CATEGORY = 'layout'
TAGS = 'arrange, order, forward, layer'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 1.5, 11.5, 11.5, 2.4)), body(box(12.5, 12.5, 22.5, 22.5, 2.4, 2.4, 3.6, 2.4)),
        over(body(box(7.5, 7.5, 16.5, 16.5, 2.4))),
    )
