"""A play mark and the line it stops at."""
from nuglyph.parts import *

LUCIDE = 'skip-forward'
CATEGORY = 'media'
TAGS = 'next, track, end'
STATUS = 'approved'


def draw():
    return Icon(body([(2.5, 2.2, 3), (18.4, 12, 3.2), (2.5, 21.8, 3)]),
                line((21, 3), (21, 21), heavy=2.8, filled=((20.7, 3), (20.7, 21))))
