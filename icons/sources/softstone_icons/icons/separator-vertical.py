"""separator-horizontal, turned."""
from softstone_icons.parts import *

LUCIDE = 'separator-vertical'
CATEGORY = 'layout'
TAGS = 'divider, split, resize columns, rule'
STATUS = 'approved'


def draw():
    return Icon(
        line((12, 3), (12, 21)),
        chevron(180, 5, 12, 4.4, 9, 2),
        chevron(0, 19, 12, 4.4, 9, 2),
        sign=True,
    )
