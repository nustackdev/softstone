"""A level line in a round body."""
from softstone_icons.parts import *

LUCIDE = 'circle-minus'
CATEGORY = 'status'
TAGS = 'remove, subtract, collapse, less'
STATUS = 'approved'


def draw():
    return Icon(circle(), minus_mark(r=4.6))
