"""The H and the 1 of softstone display on one foot. The 1 is smaller."""
from softstone_icons.parts import *

LUCIDE = 'heading-1'
CATEGORY = 'writing'
TAGS = 'h1, title, headline, first level'
STATUS = 'approved'


def draw():
    return Icon(
        line((2.5, 4), (2.5, 20), heavy=2.5), line((11, 4), (11, 20), heavy=2.5),
        line((2.5, 11.5), (11, 11.5), heavy=2.5),
        line((20, 9.8), (20, 20), heavy=2.5), line((15.7, 13), (20.4, 10.4), heavy=2.5),
        clear(box(13, 5, 24, 9.8, 0)),
        sign=True,
    )
