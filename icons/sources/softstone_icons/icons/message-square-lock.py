"""The bubble of `message-square` with the lock of folder-lock over its lower right corner."""
from softstone_icons.parts import *

LUCIDE = 'message-square-lock'
CATEGORY = 'people'
TAGS = 'private, encrypted, secure chat'
STATUS = 'approved'


def draw():
    bubble = body([(1.5, 1.5, FIRM), (22.5, 1.5, FIRM), (22.5, 19.2, 6.4), (6.8, 19.2, 1.6), (1.5, 23.4, 1.2)])
    return Icon(
        bubble,
        clear(box(11.5, 10.7, 27, 27, 6, 0, 0, 0)),
        body(box(13.4, 16.3, 22.6, 22.6, 1.6, 1.6, 2.4, 2.4)),
        line((15.7, 16.8), (15.7, 13.2, (2.4, 2.2)), (20.3, 13.2, (2.2, 2.4)), (20.3, 16.8), ink=True),
    )
