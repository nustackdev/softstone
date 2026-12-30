"""Off: the lower part of the speaker leans on the slash, what is above it goes. One wave stays, cut short."""
from softstone_icons.parts import *

LUCIDE = 'volume-off'
CATEGORY = 'media'
TAGS = 'mute, silent, sound off, audio'
STATUS = 'approved'


def draw():
    beside = [(0, 0), (24, 24), (26.2, 21.8), (2.2, -2.2)]      # white along the upper side of the slash only
    return Icon(
        body([(1.5, 7.4, 2), (8.9, 7.4, .3), (13.4, 11.9, .3), (13.4, 22, 3), (6.2, 16.6, 1.2), (1.5, 16.6, 2)]),
        line((19, 3.6), (23.1, 12, 9), (19, 20.4)), clear(box(15, 15.4, 25, 22, 0)),
        clear(beside),
        line((2.6, 2.6), (21.4, 21.4), ink=True),
    )
