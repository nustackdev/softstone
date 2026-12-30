"""A chevron, and the line it points at."""
from softstone_icons.parts import *

LUCIDE = 'chevron-last'
CATEGORY = 'signs'
TAGS = 'last page, end, skip forward'
STATUS = 'approved'


def draw():
    return Icon(chevron(0, x=9.8), line((17.5, 4.9), (17.5, 19.1)), sign=True)
