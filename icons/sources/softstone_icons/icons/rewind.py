"""The two play marks of fast-forward, turned back."""
from softstone_icons.parts import *

LUCIDE = 'rewind'
CATEGORY = 'media'
TAGS = 'back, speed, media, video, audio'
STATUS = 'approved'


def draw():
    return Icon([body(triangle(x, 12, 14, -90)) for x in (18.9, 7.1)])
