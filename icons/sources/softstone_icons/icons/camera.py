"""A body with a hump and a round lens."""
from softstone_icons.parts import *

LUCIDE = 'camera'
CATEGORY = 'media'
TAGS = 'photo, picture, shot, lens'
STATUS = 'approved'


def draw():
    return Icon(
        body(mirror([(1.5, 21, 5), (1.5, 6, FIRM), (6.4, 6, 1.4), (8.6, 2.5, 1.8)])),
        hole(round_form(12, 13.2, 3.8)),
    )
