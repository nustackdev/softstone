"""The lens of search with an x in it."""
from softstone_icons.parts import *

LUCIDE = 'search-x'
CATEGORY = 'layout'
TAGS = 'no results, nothing found, clear search'
STATUS = 'approved'


def draw():
    mark = x_mark(10, 10, 3)
    for part in mark:
        part.more['heavy'] = LINE   # thicker it is a clot
    return Icon(lens(), mark, sign=True)
