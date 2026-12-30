"""A check over a level line."""
from softstone_icons.parts import *

LUCIDE = 'check-line'
CATEGORY = 'signs'
TAGS = 'done, signed off, complete, confirm'
STATUS = 'approved'


def draw():
    return Icon(line((4, 9.3), (9.4, 14.6, 2.7), (20, 3)), line((3, 20.8), (21, 20.8)), sign=True)
