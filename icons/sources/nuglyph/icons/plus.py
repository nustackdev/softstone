"""Two lines that cross."""
from nuglyph.parts import *

LUCIDE = 'plus'
CATEGORY = 'signs'
TAGS = 'add, new, create'
STATUS = 'approved'


def draw():
    return Icon(plus_mark(r=9), sign=True)
