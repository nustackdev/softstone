"""A calendar with an arrow down in the clear corner."""
from softstone_icons.parts import *

LUCIDE = 'calendar-arrow-down'
CATEGORY = 'people'
TAGS = 'sort dates, newest first, download calendar'
STATUS = 'approved'
ALLOWED = {'thick': 'the shaft and both wings of a small head meet in one tip'}


def draw():
    return Icon(month(), clear(box(10.9, 9, 27, 27, 0)),
                [line(*p.points, ink=True) for p in arrow(90, 17.6, 17.1, 10.4, 4.4, 1.4)])
