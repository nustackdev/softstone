"""Two play marks, one after the other."""
from softstone_icons.parts import *

LUCIDE = 'fast-forward'
CATEGORY = 'media'
TAGS = 'skip, speed, media, video, audio'
STATUS = 'approved'


def draw():
    return Icon([body(triangle(x, 12, 14, 90)) for x in (5.1, 16.9)])
