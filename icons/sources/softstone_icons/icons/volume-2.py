"""A speaker and two waves."""
from softstone_icons.parts import *

LUCIDE = 'volume-2'
CATEGORY = 'media'
TAGS = 'sound, loud, speaker, audio'
STATUS = 'approved'


def draw():
    return Icon(
        body([(1.5, 7.4, 2), (6.2, 7.4, 1.2), (13.4, 2, 3), (13.4, 22, 3), (6.2, 16.6, 1.2), (1.5, 16.6, 2)]),
        line((16.5, 7.2), (19.3, 12, 5.4), (16.5, 16.8)),
        line((19.4, 3.6), (23.5, 12, 9), (19.4, 20.4)),
    )
