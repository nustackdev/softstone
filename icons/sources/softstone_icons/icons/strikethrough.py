"""The S of softstone display, drawn whole and cut by the line that runs over its spine."""
from softstone_icons.parts import *

LUCIDE = 'strikethrough'
CATEGORY = 'writing'
TAGS = 'cross out, delete text, done, format'
STATUS = 'approved'


def draw():
    return Icon(
        line((17.2, 4), (6, 4, (5.6, 4)), (6, 12, (4, 5.6)), (18, 12, (6, 4)), (18, 20, (4, 6)), (4.8, 20)),
        clear(box(0, 9, 24, 15, 0)),
        line((2.5, 12), (21.5, 12)),
        sign=True,
    )
