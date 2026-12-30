"""The H and the 4 of softstone display on one foot. The 4 is open above: closed, its white is lost at 16."""
from softstone_icons.parts import *

LUCIDE = 'heading-4'
CATEGORY = 'writing'
TAGS = 'h4, subtitle, subheading, fourth level'
STATUS = 'approved'


def draw():
    return Icon(
        line((2.5, 4), (2.5, 20), heavy=2.5), line((11, 4), (11, 20), heavy=2.5),
        line((2.5, 11.5), (11, 11.5), heavy=2.5),
        line((20.6, 12.4), (20.6, 20), heavy=2.3),
        line((18, 8.6), (14.8, 16.7, 1), (22.9, 16.7), heavy=2.3),
        clear(box(13, 5, 24, 9.8, 0)),
        sign=True,
    )
