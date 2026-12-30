"""A calendar with two bars that start and end on different days."""
from softstone_icons.parts import *

LUCIDE = 'calendar-range'
CATEGORY = 'people'
TAGS = 'from to, period, dates, event, booking'
STATUS = 'approved'


def draw():
    return Icon(month(), line((10.4, 13.9), (18, 13.9)), line((6, 17.7), (13.6, 17.7)))
