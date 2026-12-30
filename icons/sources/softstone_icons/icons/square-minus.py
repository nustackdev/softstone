"""A level line in a plain sheet."""
from nuglyph.parts import *

LUCIDE = 'square-minus'
CATEGORY = 'status'
TAGS = 'remove, collapse, less, partly selected'
STATUS = 'approved'


def draw():
    return Icon(square(), minus_mark(r=4.6))
