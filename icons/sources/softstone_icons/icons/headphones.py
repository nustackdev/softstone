"""A band in one round sweep, and two cups that fill."""
from softstone_icons.parts import *

LUCIDE = 'headphones'
CATEGORY = 'media'
TAGS = 'audio, listen, music, sound'
STATUS = 'approved'


def draw():
    return Icon(
        line((2.5, 17), (2.5, 2.6, (11, 9.5)), (21.5, 2.6, (9.5, 11)), (21.5, 17), ink=True),
        body(box(1.5, 13.6, 7.9, 22.4, .3, 1.8, 2.4, 3)),
        body(box(16.1, 13.6, 22.5, 22.4, 1.8, .3, 3, 2.4)),
    )
