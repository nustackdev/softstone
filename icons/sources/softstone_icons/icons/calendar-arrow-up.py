"""The arrow of `calendar-arrow-down` turned up."""
from softstone_icons.parts import *

LUCIDE = 'calendar-arrow-up'
CATEGORY = 'people'
TAGS = 'sort dates, oldest first, upload calendar'
STATUS = 'approved'
ALLOWED = {'thick': 'the shaft and both wings of a small head meet in one tip'}


def draw():
    return Icon(month(), clear(box(10.9, 9, 27, 27, 0)),
                [line(*p.points, ink=True) for p in arrow(270, 17.6, 17.4, 10.2, 4.4, 1.4)])
