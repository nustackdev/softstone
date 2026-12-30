"""A line that runs right, bends and ends in an arrow up."""
from softstone_icons.parts import *

LUCIDE = 'corner-right-up'
CATEGORY = 'arrows'
TAGS = 'turn, branch, level up'
STATUS = 'approved'


def draw():
    return Icon(line((3.5, 20), (15, 20, 6), (15, 4)), line((9, 9.4), (15, 3.4, 2.4), (21, 9.4)), sign=True)
