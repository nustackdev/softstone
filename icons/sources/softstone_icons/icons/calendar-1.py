"""A calendar with the 1 of softstone display in its lower field."""
from softstone_icons.parts import *

LUCIDE = 'calendar-1'
CATEGORY = 'people'
TAGS = 'first day, single day, date, today'
STATUS = 'approved'


def draw():
    return Icon(month(), line((10.1, 15), (12.9, 13.5, .6), (12.9, 18.5)))
