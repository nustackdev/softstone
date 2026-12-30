"""A level line, and a small chevron on each side that points away from it."""
from softstone_icons.parts import *

LUCIDE = 'separator-horizontal'
CATEGORY = 'layout'
TAGS = 'divider, split, resize rows, rule'
STATUS = 'approved'


def draw():
    return Icon(
        minus_mark(12, 12, 9),
        chevron(270, 12, 5, 4.4, 9, 2),
        chevron(90, 12, 19, 4.4, 9, 2),
        sign=True,
    )
