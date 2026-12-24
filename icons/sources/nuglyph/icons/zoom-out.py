"""The lens of search with a minus in it."""
from nuglyph.parts import *

LUCIDE = 'zoom-out'
CATEGORY = 'layout'
TAGS = 'magnify, shrink, smaller, farther'
STATUS = 'approved'


def draw():
    return Icon(lens(), minus_mark(10, 10, 3.3), sign=True)
