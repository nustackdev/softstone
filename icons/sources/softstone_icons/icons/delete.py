"""The key that takes back: a flat board with a point to the left, and an x."""
from softstone_icons.parts import *

LUCIDE = 'delete'
CATEGORY = 'signs'
TAGS = 'backspace, erase, remove, clear, key'
STATUS = 'approved'


def draw():
    return Icon(body([(8.7, 4.5, 2.2), (22.5, 4.5, 3.6), (22.5, 19.5, 3.6), (8.7, 19.5, 2.2), (.2, 12, 2.6)]),
                x_mark(14.4, 12, 3.2))
