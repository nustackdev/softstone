"""The speaker of volume-1 and volume-2 without a wave, in the same place."""
from softstone_icons.parts import *

LUCIDE = 'volume'
CATEGORY = 'media'
TAGS = 'sound, speaker, audio, silent'
STATUS = 'approved'


def draw():
    return Icon(
        body([(1.5, 7.4, 2), (6.2, 7.4, 1.2), (13.4, 2, 3), (13.4, 22, 3), (6.2, 16.6, 1.2), (1.5, 16.6, 2)]),
    )
