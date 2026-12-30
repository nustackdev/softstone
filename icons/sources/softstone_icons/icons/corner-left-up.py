"""A line that runs left, bends and ends in an arrow up."""
from softstone_icons.parts import *

LUCIDE = 'corner-left-up'
CATEGORY = 'arrows'
TAGS = 'turn, branch, back up'
STATUS = 'approved'


def draw():
    return Icon(line((20.5, 20), (9, 20, 6), (9, 4)), line((3, 9.4), (9, 3.4, 2.4), (15, 9.4)), sign=True)
