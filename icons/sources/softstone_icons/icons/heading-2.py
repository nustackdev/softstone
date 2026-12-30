"""The H and the 2 of softstone display on one foot. The 2 is smaller."""
from softstone_icons.parts import *

LUCIDE = 'heading-2'
CATEGORY = 'writing'
TAGS = 'h2, subtitle, subheading, second level'
STATUS = 'approved'


def draw():
    return Icon(
        line((2.5, 4), (2.5, 20), heavy=2.5), line((11, 4), (11, 20), heavy=2.5),
        line((2.5, 11.5), (11, 11.5), heavy=2.5),
        line((15.8, 10.8), (21, 10.8, 3), (21, 14.1, 1.6), (14.2, 20.4), heavy=2.3),
        line((15.3, 19), (22.3, 19), heavy=2.3),
        clear(box(13, 20, 24, 24, 0)), clear(box(12.6, 15, 15, 24, 0)),
        sign=True,
    )
