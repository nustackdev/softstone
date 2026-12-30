"""The bubble of `message-circle` with a small `reply`: the arrow to the left, its line falling to a short foot."""
from softstone_icons.parts import *

LUCIDE = 'message-circle-reply'
CATEGORY = 'people'
TAGS = 'answer, respond, thread, comment'
STATUS = 'approved'
ALLOWED = {'thick': 'the shaft and both wings of a small head meet in one tip'}


def draw():
    bubble = body([(1.2, 2, 9), (22.8, 2, (9, 8)), (22.8, 18.8, (8, 9)), (9, 18.8, 2), (1.2, 23.4, (1.4, 1.6))])
    return Icon(
        bubble,
        line((17, 15), (17, 10.4, 3.4), (7.2, 10.4)),
        line((10.8, 6.2), (6.6, 10.4, 1.5), (10.8, 14.6)),
    )
