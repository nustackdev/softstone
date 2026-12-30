"""A line, and a chevron that points at it."""
from softstone_icons.parts import *

LUCIDE = 'chevron-first'
CATEGORY = 'signs'
TAGS = 'first page, start, beginning, skip back'
STATUS = 'approved'


def draw():
    return Icon(line((6.5, 4.9), (6.5, 19.1)), chevron(180, x=14.2), sign=True)
