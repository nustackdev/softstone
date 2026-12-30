"""A play mark and the line it stops at."""
from softstone_icons.parts import *

LUCIDE = 'skip-forward'
CATEGORY = 'media'
TAGS = 'next, track, end'
STATUS = 'approved'


def draw():
    return Icon(body(triangle(7.68, 12, 21.4, 90)),
                line((21, 3.4), (21, 20.6), heavy=2.8, filled=((20.7, 3.4), (20.7, 20.6))))
