"""The line it starts from and a play mark turned back."""
from nuglyph.parts import *

LUCIDE = 'step-back'
CATEGORY = 'media'
TAGS = 'previous frame, back, one step'
STATUS = 'draft'


def draw():
    return Icon(body([(17, 2.2, 3), (17, 21.8, 3), (1.1, 12, 3.2)]),
                line((21, 3), (21, 21), heavy=2.8, filled=((20.7, 3), (20.7, 21))))
