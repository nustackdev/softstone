"""One level line, as wide as the plus."""
from softstone_icons.parts import *

LUCIDE = 'minus'
CATEGORY = 'signs'
TAGS = 'remove, less, subtract, collapse'
STATUS = 'approved'


def draw():
    return Icon(minus_mark(12, 12, 9), sign=True)
