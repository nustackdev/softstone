"""The bubble of `message-square` with a plus in the middle of its body."""
from softstone_icons.parts import *

LUCIDE = 'message-square-plus'
CATEGORY = 'people'
TAGS = 'new comment, add note, start chat'
STATUS = 'approved'


def draw():
    bubble = body([(1.5, 1.5, FIRM), (22.5, 1.5, FIRM), (22.5, 19.2, 6.4), (6.8, 19.2, 1.6), (1.5, 23.4, 1.2)])
    return Icon(bubble, plus_mark(12, 10.4, 4))
