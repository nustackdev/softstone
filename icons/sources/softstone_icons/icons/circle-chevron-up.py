"""One chevron in a round body."""
from softstone_icons.parts import *

LUCIDE = 'circle-chevron-up'
CATEGORY = 'status'
TAGS = 'collapse, close, less, top'
STATUS = 'approved'


def draw():
    return Icon(circle(), chevron(270, w=4.4, h=8.8, bend=1.5))
