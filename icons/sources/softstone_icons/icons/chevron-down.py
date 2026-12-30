"""The chevron, turned down."""
from softstone_icons.parts import *

LUCIDE = 'chevron-down'
CATEGORY = 'signs'
TAGS = 'expand, open, more, select'
STATUS = 'approved'


def draw():
    return Icon(chevron(90, y=12.4), sign=True)
