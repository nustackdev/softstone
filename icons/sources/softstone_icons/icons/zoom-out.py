"""The lens of search with a minus in it, as thick as the signs of zoom-in and search-x."""
from softstone_icons.parts import *

LUCIDE = 'zoom-out'
CATEGORY = 'layout'
TAGS = 'magnify, shrink, smaller, farther'
STATUS = 'approved'


def draw():
    mark = minus_mark(10, 10, 3.3)
    for part in mark:
        part.more['heavy'] = LINE   # as in zoom-in and search-x
    return Icon(lens(), mark, sign=True)
