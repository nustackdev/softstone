"""One chevron in a plain sheet."""
from softstone_icons.parts import *

LUCIDE = 'square-chevron-left'
CATEGORY = 'status'
TAGS = 'back, previous, return'
STATUS = 'approved'


def draw():
    return Icon(square(), chevron(180, w=4.4, h=8.8, bend=1.5))
