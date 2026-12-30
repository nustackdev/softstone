"""The lens of search with a check in it."""
from softstone_icons.parts import *

LUCIDE = 'search-check'
CATEGORY = 'layout'
TAGS = 'found, verified, results'
STATUS = 'approved'


def draw():
    mark = check_mark(10, 10, 3.4)
    for part in mark:
        part.more['heavy'] = LINE   # thicker it is a clot
    return Icon(lens(), mark, sign=True)
