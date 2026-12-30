"""One chevron in a plain sheet."""
from softstone_icons.parts import *

LUCIDE = 'square-chevron-right'
CATEGORY = 'status'
TAGS = 'next, forward, open, more'
STATUS = 'approved'


def draw():
    return Icon(square(), chevron(0, w=4.4, h=8.8, bend=1.5))
