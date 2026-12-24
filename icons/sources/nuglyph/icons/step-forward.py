"""The line it starts from and a play mark."""
from nuglyph.parts import *

LUCIDE = 'step-forward'
CATEGORY = 'media'
TAGS = 'next frame, advance, forward, one step'
STATUS = 'draft'


def draw():
    return Icon(body([(7, 2.2, 3), (22.9, 12, 3.2), (7, 21.8, 3)]),
                line((3, 3), (3, 21), heavy=2.8, filled=((3.3, 3), (3.3, 21))))
