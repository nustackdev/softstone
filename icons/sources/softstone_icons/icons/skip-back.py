"""A play mark turned back and the line it stops at."""
from softstone_icons.parts import *

LUCIDE = 'skip-back'
CATEGORY = 'media'
TAGS = 'previous, back, track, rewind'
STATUS = 'approved'


def draw():
    return Icon(body(triangle(16.32, 12, 21.4, -90)),
                line((3, 3.4), (3, 20.6), heavy=2.8, filled=((3.3, 3.4), (3.3, 20.6))))
