"""A dot and two waves, each wave one bend."""
from softstone_icons.parts import *

LUCIDE = 'rss'
CATEGORY = 'code'
TAGS = 'feed, blog, news, subscribe'
STATUS = 'approved'


def draw():
    return Icon(
        dot(4.3, 19.7, 2.1),
        line((3, 11), (13, 11, 9.4), (13, 21)),
        line((3, 3.4), (20.6, 3.4, 16.6), (20.6, 21)),
        sign=True,
    )
