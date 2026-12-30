"""Two level lines in a round body."""
from softstone_icons.parts import *

LUCIDE = 'circle-equal'
CATEGORY = 'status'
TAGS = 'same, equals, result, math'
STATUS = 'approved'


def draw():
    return Icon(circle(), minus_mark(y=9.7, r=4.6), minus_mark(y=14.3, r=4.6))
