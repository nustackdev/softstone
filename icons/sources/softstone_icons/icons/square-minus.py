"""A level line in a plain sheet."""
from softstone_icons.parts import *

LUCIDE = 'square-minus'
CATEGORY = 'status'
TAGS = 'remove, collapse, less, partly selected'
STATUS = 'approved'


def draw():
    return Icon(square(), minus_mark(r=4.6))
