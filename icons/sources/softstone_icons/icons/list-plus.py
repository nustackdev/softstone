"""Three rows, and a plus that ends the last one. It stands out to the right, apart from the text."""
from softstone_icons.parts import *

LUCIDE = 'list-plus'
CATEGORY = 'signs'
TAGS = 'add to list, new item, append, queue'
STATUS = 'approved'


def draw():
    parts = [line((2.5, y), (x, y)) for y, x in ((5, 17), (12, 17), (19, 10.4))] + plus_mark(18.9, 19, 3.5)
    for part in parts:
        part.more['heavy'] = 2.4
    return Icon(parts, sign=True)
