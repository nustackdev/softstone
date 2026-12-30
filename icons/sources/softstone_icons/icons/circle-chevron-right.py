"""One chevron in a round body."""
from softstone_icons.parts import *

LUCIDE = 'circle-chevron-right'
CATEGORY = 'status'
TAGS = 'next, forward, open, more'
STATUS = 'approved'


def draw():
    return Icon(circle(), chevron(0, w=4.4, h=8.8, bend=1.5))
