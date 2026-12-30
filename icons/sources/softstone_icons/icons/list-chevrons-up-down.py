"""Three rows, and two chevrons beside them, back to back: they open the list."""
from softstone_icons.parts import *

LUCIDE = 'list-chevrons-up-down'
CATEGORY = 'signs'
TAGS = 'expand, unfold, open, more'
STATUS = 'approved'


def draw():
    parts = ([line((2.5, y), (11, y)) for y in (5, 12, 19)]
             + [chevron(270, 18, 6.2, 3.8, 7.6, 1.8), chevron(90, 18, 17.8, 3.8, 7.6, 1.8)])
    for part in parts:
        part.more['heavy'] = 2.4
    return Icon(parts, sign=True)
