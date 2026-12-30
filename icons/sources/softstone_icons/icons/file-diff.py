"""A page with a plus over a minus. As in lucide it has no fold: the plus needs the room."""
from softstone_icons.parts import *

LUCIDE = 'file-diff'
CATEGORY = 'files'
TAGS = 'changes, compare, patch, added and removed'
STATUS = 'approved'


def draw():
    return Icon(page(fold=False), plus_mark(12, 10.6, 3.6), minus_mark(12, 17.6, 3.6))
