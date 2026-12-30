"""A low box on two feet with a light."""
from softstone_icons.parts import *

LUCIDE = 'radio-receiver'
CATEGORY = 'media'
TAGS = 'fm, audio, tuner, device, music'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 6, 22.5, 16, 3.4)), line((15, 11), (18, 11)),
        [line((x, 15), (x, 19), ink=True) for x in (6, 18)],
    )
