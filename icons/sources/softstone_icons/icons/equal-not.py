"""The two lines of equal, struck through."""
from softstone_icons.parts import *

LUCIDE = 'equal-not'
CATEGORY = 'signs'
TAGS = 'not equal, unequal, different, math'
STATUS = 'approved'


def draw():
    return Icon([line((4.5, y), (19.5, y)) for y in (8.5, 15.5)], line((16.9, 3), (7.1, 21)), sign=True)
