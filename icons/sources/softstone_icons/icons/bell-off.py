"""Off: the right foot goes, it would run along the slash. The clapper is a dash in the middle of the bell."""
from softstone_icons.parts import *

LUCIDE = 'bell-off'
CATEGORY = 'people'
TAGS = 'mute, silent, no notifications'
STATUS = 'approved'


def draw():
    return Icon(bell(clapper=False), line((9.4, 21.6), (14.6, 21.6)), clear(box(16, 13.4, 24, 24, 0)), slash())
