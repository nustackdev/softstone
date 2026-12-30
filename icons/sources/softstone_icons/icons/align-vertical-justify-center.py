"""A short bar over a guide and a long one under it."""
from softstone_icons.parts import *

LUCIDE = 'align-vertical-justify-center'
CATEGORY = 'layout'
TAGS = 'pack middle, flex center, distribute, arrange'
STATUS = 'approved'


def draw():
    return Icon(
        line((1, 12), (23, 12), heavy=2.8),
        body(box(7, 1.5, 17, 8.5, 2.4)), body(box(4.5, 15.5, 19.5, 22.5, 2.4)),
    )
