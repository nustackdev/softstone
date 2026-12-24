"""A play mark turned back and the line it stops at."""
from nuglyph.parts import *

LUCIDE = 'skip-back'
CATEGORY = 'media'
TAGS = 'previous, back, track, rewind'
STATUS = 'draft'


def draw():
    return Icon(body([(21.5, 2.2, 3), (21.5, 21.8, 3), (5.6, 12, 3.2)]),
                line((3, 3), (3, 21), heavy=2.8, filled=((3.3, 3), (3.3, 21))))
