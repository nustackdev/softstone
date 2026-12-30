"""A round face with one bent hand, between two straps."""
from softstone_icons.parts import *

LUCIDE = 'watch'
CATEGORY = 'media'
TAGS = 'time, wrist, clock, wearable'
STATUS = 'approved'


def draw():
    strap = [(8.4, 1.2, 1.6), (15.6, 1.2, 1.6), (17, 8, .3), (7, 8, .3)]
    face = round_form(12, 12, 7.1)
    return Icon(
        body(strap), body(turn(strap, 180)), clear(face), body(face), line((12, 8.5), (12, 12.8, 1.2), (14.9, 14.3)),
    )
