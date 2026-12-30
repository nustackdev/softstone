"""The H and the 6 of softstone display on one foot. The 6 is as small as the 2 of `heading-2`."""
from softstone_icons.parts import *

LUCIDE = 'heading-6'
CATEGORY = 'writing'
TAGS = 'h6, subtitle, subheading, sixth level'
STATUS = 'approved'


def draw():
    return Icon(
        line((2.5, 4), (2.5, 20), heavy=2.5), line((11, 4), (11, 20), heavy=2.5),
        line((2.5, 11.5), (11, 11.5), heavy=2.5),
        line((20.6, 10.8), (15.3, 10.8, 2.9), (15.3, 16), heavy=2.3),
        line((15.3, 14.8, .4), (21.2, 14.8, 2), (21.2, 19, 2), (15.3, 19, 2), closed=True, heavy=2.3),
        sign=True,
    )
