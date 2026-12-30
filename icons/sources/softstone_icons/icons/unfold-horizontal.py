"""fold-horizontal with its arrows the other way: they point away from the dashed line."""
from softstone_icons.parts import *

LUCIDE = 'unfold-horizontal'
CATEGORY = 'layout'
TAGS = 'expand, widen, open, stretch'
STATUS = 'approved'


def draw():
    parts = [line((12, a), (12, a + 3)) for a in (1.5, 7.5, 13.5, 19.5)]
    parts += arrow(180, 5, 12, 7, 4.6, 2.6) + arrow(0, 19, 12, 7, 4.6, 2.6)
    for part in parts:
        part.more['heavy'] = 2.4
    return Icon(parts, sign=True)
