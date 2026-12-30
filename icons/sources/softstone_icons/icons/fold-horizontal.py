"""Two small arrows that point to a dashed line."""
from softstone_icons.parts import *

LUCIDE = 'fold-horizontal'
CATEGORY = 'layout'
TAGS = 'collapse, narrow, close, squeeze'
STATUS = 'approved'


def draw():
    parts = [line((12, a), (12, a + 3)) for a in (1.5, 7.5, 13.5, 19.5)]
    parts += arrow(0, 4.8, 12, 7, 4.6, 2.6) + arrow(180, 19.2, 12, 7, 4.6, 2.6)
    for part in parts:
        part.more['heavy'] = 2.4
    return Icon(parts, sign=True)
