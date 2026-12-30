"""A line that runs left, bends and ends in an arrow down."""
from softstone_icons.parts import *

LUCIDE = 'corner-left-down'
CATEGORY = 'arrows'
TAGS = 'turn, branch, merge down'
STATUS = 'approved'


def draw():
    return Icon(line((20.5, 4), (9, 4, 6), (9, 20)), line((3, 14.6), (9, 20.6, 2.4), (15, 14.6)), sign=True)
