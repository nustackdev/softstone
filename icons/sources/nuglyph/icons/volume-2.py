"""A speaker and two waves."""
from nuglyph.parts import *

LUCIDE = 'volume-2'
CATEGORY = 'media'
TAGS = 'sound, loud, speaker, audio'
STATUS = 'draft'


def draw():
    return Icon(
        body([(1.5, 7.4, 2), (6.2, 7.4, 1.2), (13.4, 2, 3), (13.4, 22, 3), (6.2, 16.6, 1.2), (1.5, 16.6, 2)]),
        line((17, 8.4), (18.8, 12, 2.8), (17, 15.6)),
        line((20, 4.4), (22.6, 12, 6), (20, 19.6)),
    )
