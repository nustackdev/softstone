"""The line it starts from and a play mark."""
from softstone_icons.parts import *

LUCIDE = 'step-forward'
CATEGORY = 'media'
TAGS = 'next frame, advance, forward, one step'
STATUS = 'approved'


def draw():
    return Icon(body(triangle(13.18, 12, 21.4, 90)),
                line((3, 3.4), (3, 20.6), heavy=2.8, filled=((3.3, 3.4), (3.3, 20.6))))
