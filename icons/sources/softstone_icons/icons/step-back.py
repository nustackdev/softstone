"""The line it starts from and a play mark turned back."""
from softstone_icons.parts import *

LUCIDE = 'step-back'
CATEGORY = 'media'
TAGS = 'previous frame, back, one step'
STATUS = 'approved'


def draw():
    return Icon(body(triangle(10.82, 12, 21.4, -90)),
                line((21, 3.4), (21, 20.6), heavy=2.8, filled=((20.7, 3.4), (20.7, 20.6))))
