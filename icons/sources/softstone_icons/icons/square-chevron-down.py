"""One chevron in a plain sheet."""
from softstone_icons.parts import *

LUCIDE = 'square-chevron-down'
CATEGORY = 'status'
TAGS = 'expand, open, dropdown, more'
STATUS = 'approved'


def draw():
    return Icon(square(), chevron(90, w=4.4, h=8.8, bend=1.5))
