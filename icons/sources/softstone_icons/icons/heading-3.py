"""The H and the 3 of softstone display on one foot. The 3 is as small as the 2 of heading-2."""
from softstone_icons.parts import *

LUCIDE = 'heading-3'
CATEGORY = 'writing'
TAGS = 'h3, subtitle, subheading, third level'
STATUS = 'approved'


def draw():
    return Icon(
        line((2.5, 4), (2.5, 20), heavy=2.5), line((11, 4), (11, 20), heavy=2.5),
        line((2.5, 11.5), (11, 11.5), heavy=2.5),
        line((15.2, 10.8), (20.7, 10.8, 2), (20.7, 13.6, 1.1), (18.9, 14.9, .8), (16.8, 14.9), heavy=2.3),
        line((16.8, 14.9), (19.1, 14.9, .8), (21.2, 16.2, 1.1), (21.2, 19, 2), (15, 19), heavy=2.3),
        sign=True,
    )
