"""Off: the right cup leans on the slash, the white runs along its lower side only."""
from softstone_icons.parts import *

LUCIDE = 'headphone-off'
CATEGORY = 'media'
TAGS = 'mute, no sound, audio, silent'
STATUS = 'approved'


def draw():
    return Icon(
        line((2.5, 17), (2.5, 2.6, (11, 9.5)), (21.5, 2.6, (9.5, 11)), (21.5, 17), ink=True),
        body(box(1.5, 13.6, 7.9, 22.4, .3, 1.8, 2.4, 3)),
        slash(),
        body([(14.6, 13.6, .3), (22.5, 13.6, .3), (22.5, 19.5, .3), (20, 19.5, .3)],
             white=[(17.1, 15.6, .6), (20.5, 15.6, .6), (20.5, 19, .6)]),
    )
