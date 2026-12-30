"""The bubble of `message-circle` with an x in the middle of its body."""
from softstone_icons.parts import *

LUCIDE = 'message-circle-x'
CATEGORY = 'people'
TAGS = 'delete, close chat, reject, failed'
STATUS = 'approved'


def draw():
    bubble = body([(1.2, 2, 9), (22.8, 2, (9, 8)), (22.8, 18.8, (8, 9)), (9, 18.8, 2), (1.2, 23.4, (1.4, 1.6))])
    return Icon(bubble, x_mark(12, 10.4, 3.4))
