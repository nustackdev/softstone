"""Two level lines and two that lean a little."""
from softstone_icons.parts import *

LUCIDE = 'hash'
CATEGORY = 'signs'
TAGS = 'number, channel, topic, hashtag'
STATUS = 'approved'


def draw():
    return Icon(
        line((3, 8.5), (21, 8.5)), line((3, 15.5), (21, 15.5)),
        line((9.8, 2.6), (7.4, 21.4)), line((16.6, 2.6), (14.2, 21.4)),
        sign=True,
    )
