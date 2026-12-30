"""The arrow of `reply` with a second head in front of it."""
from softstone_icons.parts import *

LUCIDE = 'reply-all'
CATEGORY = 'people'
TAGS = 'answer everyone, respond, email back'
STATUS = 'approved'


def draw():
    return Icon(
        line((21.5, 19), (21.5, 11.5, (7, 8.4)), (9.6, 11.5)),
        line((14.4, 5.8), (8.7, 11.5, 2.4), (14.4, 17.2)),
        line((8, 5.8), (2.3, 11.5, 2.4), (8, 17.2)),
        sign=True,
    )
