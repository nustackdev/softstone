"""One chevron in a round body."""
from nuglyph.parts import *

LUCIDE = 'circle-chevron-left'
CATEGORY = 'status'
TAGS = 'back, previous, return'
STATUS = 'approved'


def draw():
    return Icon(circle(), chevron(180, w=4.4, h=8.8, bend=1.5))
