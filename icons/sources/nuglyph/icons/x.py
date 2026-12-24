"""Two slants that cross."""
from nuglyph.parts import *

LUCIDE = 'x'
CATEGORY = 'signs'
TAGS = 'close, cancel, remove, dismiss'
STATUS = 'approved'


def draw():
    return Icon(x_mark(r=7), sign=True)
