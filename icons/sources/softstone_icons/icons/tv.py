"""A flat screen with an antenna."""
from softstone_icons.parts import *

LUCIDE = 'tv'
CATEGORY = 'media'
TAGS = 'television, screen, show, watch'
STATUS = 'approved'


def draw():
    return Icon(body(box(1.5, 7, 22.5, 21.5, FIRM)), line((7, 2.2), (12, 8, .3), (17, 2.2), ink=True))
