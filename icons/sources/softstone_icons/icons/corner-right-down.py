"""A line that runs right, bends and ends in an arrow down."""
from softstone_icons.parts import *

LUCIDE = 'corner-right-down'
CATEGORY = 'arrows'
TAGS = 'turn, branch, merge down'
STATUS = 'approved'


def draw():
    return Icon(line((3.5, 4), (15, 4, 6), (15, 20)), line((9, 14.6), (15, 20.6, 2.4), (21, 14.6)), sign=True)
