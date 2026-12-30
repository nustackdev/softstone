"""The bubble of `message-square` with a round mark at its upper right corner, which is clear for it."""
from softstone_icons.parts import *

LUCIDE = 'message-square-dot'
CATEGORY = 'people'
TAGS = 'unread, notification, new message'
STATUS = 'approved'


def draw():
    bubble = body([(1.5, 1.5, FIRM), (22.5, 1.5, FIRM), (22.5, 19.2, 6.4), (6.8, 19.2, 1.6), (1.5, 23.4, 1.2)])
    return Icon(bubble, clear(box(12.6, -3, 27, 11.4, 0, 0, 0, 4.5)), body(round_form(18.6, 5.4, 4.1)))
