"""Two level lines in a plain sheet."""
from softstone_icons.parts import *

LUCIDE = 'square-equal'
CATEGORY = 'status'
TAGS = 'same, equals, result, math'
STATUS = 'approved'


def draw():
    return Icon(square(), minus_mark(y=9.7, r=4.6), minus_mark(y=14.3, r=4.6))
