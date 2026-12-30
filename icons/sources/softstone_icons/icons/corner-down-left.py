"""A line that comes down, bends and ends in an arrow to the left."""
from softstone_icons.parts import *

LUCIDE = 'corner-down-left'
CATEGORY = 'arrows'
TAGS = 'enter, return, new line, submit'
STATUS = 'approved'


def draw():
    return Icon(line((20, 3.5), (20, 15, 6), (4, 15)), line((9.4, 9), (3.4, 15, 2.4), (9.4, 21)), sign=True)
