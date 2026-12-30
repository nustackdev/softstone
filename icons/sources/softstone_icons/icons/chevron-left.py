"""The chevron, turned left."""
from softstone_icons.parts import *

LUCIDE = 'chevron-left'
CATEGORY = 'signs'
TAGS = 'back, previous, collapse'
STATUS = 'approved'


def draw():
    return Icon(chevron(180, x=11.6), sign=True)
