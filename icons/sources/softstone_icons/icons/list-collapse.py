"""Three rows, and two chevrons that open them."""
from softstone_icons.parts import *

LUCIDE = 'list-collapse'
CATEGORY = 'signs'
TAGS = 'accordion, fold, sections, details'
STATUS = 'approved'


def draw():
    parts = ([line((11.2, y), (22.2, y)) for y in (5, 12, 19)]
             + [chevron(0, 4.4, y, 3.6, 6.8, 1.6) for y in (5, 19)])
    for part in parts:
        part.more['heavy'] = 2.4
    return Icon(parts, sign=True)
