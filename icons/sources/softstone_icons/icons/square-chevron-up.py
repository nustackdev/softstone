"""One chevron in a plain sheet."""
from softstone_icons.parts import *

LUCIDE = 'square-chevron-up'
CATEGORY = 'status'
TAGS = 'collapse, close, less, top'
STATUS = 'approved'


def draw():
    return Icon(square(), chevron(270, w=4.4, h=8.8, bend=1.5))
