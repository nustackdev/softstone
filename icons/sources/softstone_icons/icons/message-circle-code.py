"""The bubble of `message-circle` with the two chevrons of `square-code`."""
from softstone_icons.parts import *

LUCIDE = 'message-circle-code'
CATEGORY = 'people'
TAGS = 'review, snippet, developer, comment'
STATUS = 'approved'


def draw():
    bubble = body([(1.2, 2, 9), (22.8, 2, (9, 8)), (22.8, 18.8, (8, 9)), (9, 18.8, 2), (1.2, 23.4, (1.4, 1.6))])
    return Icon(
        bubble,
        line((9.8, 6.8), (6.6, 10.4, 1.4), (9.8, 14)),
        line((14.2, 6.8), (17.4, 10.4, 1.4), (14.2, 14)),
    )
