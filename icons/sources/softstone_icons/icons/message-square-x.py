"""The bubble of `message-square` with an x in the middle of its body."""
from softstone_icons.parts import *

LUCIDE = 'message-square-x'
CATEGORY = 'people'
TAGS = 'delete, close chat, reject, failed'
STATUS = 'approved'


def draw():
    bubble = body([(1.5, 1.5, FIRM), (22.5, 1.5, FIRM), (22.5, 19.2, 6.4), (6.8, 19.2, 1.6), (1.5, 23.4, 1.2)])
    return Icon(bubble, x_mark(12, 10.4, 3.4))
