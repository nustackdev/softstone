"""One body, soft at every point."""
from nuglyph.parts import *

LUCIDE = 'play'
CATEGORY = 'media'
TAGS = 'start, run, video'
STATUS = 'approved'


def draw():
    return Icon(body(triangle(10.33, 12, 25.4, 90)))
