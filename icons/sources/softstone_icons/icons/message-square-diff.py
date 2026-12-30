"""The bubble of `message-square` with a plus above a minus."""
from softstone_icons.parts import *

LUCIDE = 'message-square-diff'
CATEGORY = 'people'
TAGS = 'changes, review, compare, suggestion'
STATUS = 'approved'


def draw():
    bubble = body([(1.5, 1.5, FIRM), (22.5, 1.5, FIRM), (22.5, 19.2, 6.4), (6.8, 19.2, 1.6), (1.5, 23.4, 1.2)])
    return Icon(bubble, plus_mark(12, 8.4, 3), minus_mark(12, 14.2, 3))
