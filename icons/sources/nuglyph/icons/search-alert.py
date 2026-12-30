"""The lens of search with an exclamation mark in it."""
from nuglyph.parts import *

LUCIDE = 'search-alert'
CATEGORY = 'layout'
TAGS = 'warning, problem, attention, no results'
STATUS = 'approved'


def draw():
    mark = line((10, 5.9), (10, 9.7), heavy=LINE), dot(10, 12.9)
    return Icon(lens(), mark, sign=True)
