"""A calendar with six days in its lower field."""
from softstone_icons.parts import *

LUCIDE = 'calendar-days'
CATEGORY = 'people'
TAGS = 'date, month, schedule, week'
STATUS = 'approved'


def draw():
    return Icon(month(), [dot(x, y, 1.3, 1.1) for y in (14.1, 17.9) for x in (7, 12, 17)])
