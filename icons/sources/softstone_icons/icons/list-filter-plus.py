"""The three rows of list-filter, a little to the left, and a plus in the lower right corner, as in funnel-plus."""
from softstone_icons.parts import *

LUCIDE = 'list-filter-plus'
CATEGORY = 'signs'
TAGS = 'add filter, new condition, sort, refine'
STATUS = 'approved'


def draw():
    parts = [line((10.6 - half, y), (10.6 + half, y)) for y, half in ((5, 9), (12, 5.8), (19, 2.6))]
    parts += plus_mark(19, 19, 3.5)
    for part in parts:
        part.more['heavy'] = 2.4
    return Icon(parts, sign=True)
