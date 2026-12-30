"""Three rows, and a minus that ends the last one. It stands out to the right, apart from the text."""
from softstone_icons.parts import *

LUCIDE = 'list-minus'
CATEGORY = 'signs'
TAGS = 'remove from list, fewer items, take out'
STATUS = 'approved'


def draw():
    parts = [line((2.5, y), (x, y)) for y, x in ((5, 17), (12, 17), (19, 7.5))] + minus_mark(18.9, 19, 3.5)
    for part in parts:
        part.more['heavy'] = 2.4
    return Icon(parts, sign=True)
