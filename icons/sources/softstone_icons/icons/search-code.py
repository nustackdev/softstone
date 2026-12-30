"""The lens of search with the two chevrons of code in it, steep, so both have room."""
from softstone_icons.parts import *

LUCIDE = 'search-code'
CATEGORY = 'layout'
TAGS = 'find in code, source, inspect, grep'
STATUS = 'approved'


def draw():
    mark = [line((10 + k * 1.35, 7), (10 + k * 3.5, 10, 1), (10 + k * 1.35, 13), heavy=LINE) for k in (-1, 1)]
    return Icon(lens(), mark, sign=True)
