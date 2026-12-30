"""Three rows, and a check that ends the last one. It stands out to the right, apart from the text."""
from softstone_icons.parts import *

LUCIDE = 'list-check'
CATEGORY = 'signs'
TAGS = 'tasks, done, checked, complete'
STATUS = 'approved'


def draw():
    parts = [line((2.5, y), (x, y)) for y, x in ((5, 17), (12, 17), (19, 10.4))] + check_mark(18.4, 19, 3.7)
    for part in parts:
        part.more['heavy'] = 2.4
    return Icon(parts, sign=True)
