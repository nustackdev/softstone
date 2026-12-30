"""A calendar with a minus in the middle of its lower field, as in `calendar-plus`."""
from softstone_icons.parts import *

LUCIDE = 'calendar-minus'
CATEGORY = 'people'
TAGS = 'remove event, less, delete date'
STATUS = 'approved'


def draw():
    return Icon(month(), minus_mark(12, 15.8, 3.4))
