"""A plus over a minus."""
from softstone_icons.parts import *

LUCIDE = 'diff'
CATEGORY = 'signs'
TAGS = 'plus minus, changes, compare, added, removed'
STATUS = 'approved'


def draw():
    return Icon(plus_mark(12, 9.2, 7.2), line((4.8, 21), (19.2, 21)), sign=True)
