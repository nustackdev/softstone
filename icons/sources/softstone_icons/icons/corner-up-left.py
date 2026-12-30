"""A line that rises, bends and ends in an arrow to the left."""
from softstone_icons.parts import *

LUCIDE = 'corner-up-left'
CATEGORY = 'arrows'
TAGS = 'reply, back, turn, return'
STATUS = 'approved'


def draw():
    return Icon(line((20, 20.5), (20, 9, 6), (4, 9)), line((9.4, 3), (3.4, 9, 2.4), (9.4, 15)), sign=True)
