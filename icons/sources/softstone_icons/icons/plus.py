"""Two lines that cross."""
from softstone_icons.parts import *

LUCIDE = 'plus'
CATEGORY = 'signs'
TAGS = 'add, new, create'
STATUS = 'approved'


def draw():
    return Icon(plus_mark(r=9), sign=True)
