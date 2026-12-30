"""The arrow of `clock-arrow-down` turned up."""
from softstone_icons.parts import *

LUCIDE = 'clock-arrow-up'
CATEGORY = 'people'
TAGS = 'sort by time, oldest first, later'
STATUS = 'approved'
ALLOWED = {'thick': 'the shaft and both wings of a small head meet in one tip'}


def draw():
    return Icon(circle(), clear(box(12.4, 13.1, 27, 27, 3.4, 0, 0, 0)),
                line((11.4, 5.4), (11.4, 10.6, 1.2), (15.6, 10.6)),
                [line(*p.points, ink=True) for p in arrow(270, 18.4, 18.9, 7.4, 3.7, 1.2)])
