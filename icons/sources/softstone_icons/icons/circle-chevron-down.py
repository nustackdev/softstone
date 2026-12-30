"""One chevron in a round body."""
from softstone_icons.parts import *

LUCIDE = 'circle-chevron-down'
CATEGORY = 'status'
TAGS = 'expand, open, dropdown, more'
STATUS = 'approved'


def draw():
    return Icon(circle(), chevron(90, w=4.4, h=8.8, bend=1.5))
