"""The bubble of `message-square` with the three dots of message-circle-more."""
from softstone_icons.parts import *

LUCIDE = 'message-square-more'
CATEGORY = 'people'
TAGS = 'typing, comment, conversation, options'
STATUS = 'approved'


def draw():
    bubble = body([(1.5, 1.5, FIRM), (22.5, 1.5, FIRM), (22.5, 19.2, 6.4), (6.8, 19.2, 1.6), (1.5, 23.4, 1.2)])
    return Icon(bubble, [dot(x, 10.4, 1.4) for x in (7.5, 12, 16.5)])
