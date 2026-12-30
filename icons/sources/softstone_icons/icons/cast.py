"""A screen whose open corner sends two waves, each one bend.
The upper left corner is smaller than FIRM, so the short end below it stands straight."""
from softstone_icons.parts import *

LUCIDE = 'cast'
CATEGORY = 'media'
TAGS = 'stream, airplay, chromecast, tv, mirror'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 3, 22.5, 21, 3, FIRM, 5, FIRM)), clear(box(-1, 7.4, 15.1, 25, 0, 8, 0, 0)),
        dot(2.9, 19.6, 1.4),
        line((1.5, 15), (7.5, 15, 4.6), (7.5, 21), heavy=2.4),
        line((1.5, 10.4), (12.1, 10.4, 8.6), (12.1, 21), heavy=2.4),
    )
