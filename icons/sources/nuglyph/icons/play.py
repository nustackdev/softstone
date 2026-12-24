"""One body, soft at every point."""
from nuglyph.parts import *

LUCIDE = 'play'
CATEGORY = 'media'
TAGS = 'start, run, video'
STATUS = 'approved'


def draw():
    return Icon(body([(4, 1.4, 3.4), (22.6, 12, 3.6), (4, 22.6, 3.4)]))
