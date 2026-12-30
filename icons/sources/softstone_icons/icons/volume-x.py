"""The speaker of volume-2 and a cross."""
from softstone_icons.parts import *

LUCIDE = 'volume-x'
CATEGORY = 'media'
TAGS = 'mute, silent, sound off, speaker'
STATUS = 'approved'


def draw():
    return Icon(
        body([(1.5, 7.4, 2), (6.2, 7.4, 1.2), (13.4, 2, 3), (13.4, 22, 3), (6.2, 16.6, 1.2), (1.5, 16.6, 2)]),
        x_mark(19, 12, 3.1),
    )
