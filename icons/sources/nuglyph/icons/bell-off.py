"""Off: the right foot goes, it would run along the slash; so does the clapper."""
from nuglyph.parts import *

LUCIDE = 'bell-off'
CATEGORY = 'people'
TAGS = 'mute, silent, no notifications'
STATUS = 'draft'


def draw():
    return Icon(bell(clapper=False), line((8, 21.6), (13, 21.6)), clear(box(16, 13.4, 24, 24, 0)), slash())
