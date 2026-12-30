"""fold-horizontal, turned."""
from softstone_icons.parts import *

LUCIDE = 'fold-vertical'
CATEGORY = 'layout'
TAGS = 'collapse, shorten, close, code'
STATUS = 'approved'


def draw():
    parts = [line((a, 12), (a + 3, 12)) for a in (1.5, 7.5, 13.5, 19.5)]
    parts += arrow(90, 12, 4.8, 7, 4.6, 2.6) + arrow(270, 12, 19.2, 7, 4.6, 2.6)
    for part in parts:
        part.more['heavy'] = 2.4
    return Icon(parts, sign=True)
