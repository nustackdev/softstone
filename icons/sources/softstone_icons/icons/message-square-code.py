"""The bubble of `message-square` with the two chevrons of `square-code`."""
from softstone_icons.parts import *

LUCIDE = 'message-square-code'
CATEGORY = 'people'
TAGS = 'review, snippet, developer, comment'
STATUS = 'approved'


def draw():
    bubble = body([(1.5, 1.5, FIRM), (22.5, 1.5, FIRM), (22.5, 19.2, 6.4), (6.8, 19.2, 1.6), (1.5, 23.4, 1.2)])
    return Icon(
        bubble,
        line((9.8, 6.8), (6.6, 10.4, 1.4), (9.8, 14)),
        line((14.2, 6.8), (17.4, 10.4, 1.4), (14.2, 14)),
    )
