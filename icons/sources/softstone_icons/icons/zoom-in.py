"""The lens of search with a plus in it."""
from softstone_icons.parts import *

LUCIDE = 'zoom-in'
CATEGORY = 'layout'
TAGS = 'magnify, enlarge, bigger, closer'
STATUS = 'approved'


def draw():
    mark = plus_mark(10, 10, 3.6)
    for part in mark:
        part.more['heavy'] = LINE   # thicker it is a clot
    return Icon(lens(), mark, sign=True)
