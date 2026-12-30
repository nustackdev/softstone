"""One big bend that ends in an arrow."""
from softstone_icons.parts import *

LUCIDE = 'corner-down-right'
CATEGORY = 'arrows'
TAGS = 'reply, nested, indent, turn'
STATUS = 'approved'


def draw():
    return Icon(line((4, 3.5), (4, 15, 6), (20, 15)), line((14.6, 9), (20.6, 15, 2.4), (14.6, 21)), sign=True)
