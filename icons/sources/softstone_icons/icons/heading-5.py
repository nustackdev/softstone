"""The H and the 5 of softstone display on one foot. The 5 is as small as the 2 of `heading-2`."""
from softstone_icons.parts import *

LUCIDE = 'heading-5'
CATEGORY = 'writing'
TAGS = 'h5, subtitle, subheading, fifth level'
STATUS = 'approved'


def draw():
    return Icon(
        line((2.5, 4), (2.5, 20), heavy=2.5), line((11, 4), (11, 20), heavy=2.5),
        line((2.5, 11.5), (11, 11.5), heavy=2.5),
        line((21.6, 10.8), (15.8, 10.8, .4), (15.8, 14.8, .4), (21.2, 14.8, 2), (21.2, 19, 2), (14.7, 19), heavy=2.3),
        sign=True,
    )
