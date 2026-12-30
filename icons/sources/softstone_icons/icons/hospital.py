"""The tall block with its wings, a cross over the door."""
from softstone_icons.parts import *

LUCIDE = 'hospital'
CATEGORY = 'things'
TAGS = 'clinic, medical, emergency, health'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1, 11.6, 8, 22.7, 2.4, 0, 0, 1.6)), body(box(16, 11.6, 23, 22.7, 0, 2.4, 1.6, 0)),
        clear(box(5, 1.3, 19, 24, 4, 4, 0, 0)),
        body(box(5, 1.3, 19, 22.7, 4, 4, .3, .3)),
        plus_mark(12, 8.8, 3.4),
        line((9.6, 22.7), (9.6, 16.8, 1.8), (14.4, 16.8, 1.8), (14.4, 22.7)),
        opening(box(10.6, 20, 13.4, 24, 0)),
    )
