"""A screen with a triangle that comes up from below."""
from softstone_icons.parts import *

LUCIDE = 'airplay'
CATEGORY = 'media'
TAGS = 'stream, cast, mirror, tv, wireless'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 3, 22.5, 17.5, FIRM)),
        over(body([(12, 11.2, 3), (19.2, 21.8, 2.6), (4.8, 21.8, 2.6)])),
    )
