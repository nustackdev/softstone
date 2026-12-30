"""The two bars of `circle-pause` in a plain sheet."""
from softstone_icons.parts import *

LUCIDE = 'square-pause'
CATEGORY = 'status'
TAGS = 'hold, wait, media, stop'
STATUS = 'approved'


def draw():
    return Icon(square(), line((9, 7.8), (9, 16.2)), line((15, 7.8), (15, 16.2)))
