"""Three rows, and an x that ends the last one. It stands out to the right, apart from the text."""
from softstone_icons.parts import *

LUCIDE = 'list-x'
CATEGORY = 'signs'
TAGS = 'clear list, delete items, remove all'
STATUS = 'approved'


def draw():
    parts = [line((2.5, y), (x, y)) for y, x in ((5, 17), (12, 17), (19, 10.4))] + x_mark(18.9, 19, 2.8)
    for part in parts:
        part.more['heavy'] = 2.4
    return Icon(parts, sign=True)
