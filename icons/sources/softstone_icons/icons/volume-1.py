"""A speaker and one wave, both where volume-2 has them."""
from softstone_icons.parts import *

LUCIDE = 'volume-1'
CATEGORY = 'media'
TAGS = 'sound, quiet, speaker, audio'
STATUS = 'approved'


def draw():
    return Icon(
        body([(1.5, 7.4, 2), (6.2, 7.4, 1.2), (13.4, 2, 3), (13.4, 22, 3), (6.2, 16.6, 1.2), (1.5, 16.6, 2)]),
        line((16.5, 7.2), (19.3, 12, 5.4), (16.5, 16.8)),
    )
