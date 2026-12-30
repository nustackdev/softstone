"""The lens of search with a short slash in it, as in circle-slash."""
from softstone_icons.parts import *

LUCIDE = 'search-slash'
CATEGORY = 'layout'
TAGS = 'empty, nothing found, none'
STATUS = 'approved'


def draw():
    mark = line((7.2, 12.8), (12.8, 7.2), heavy=LINE)
    return Icon(lens(), mark, sign=True)
