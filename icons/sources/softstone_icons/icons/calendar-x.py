"""A calendar with an x in the middle of its lower field."""
from softstone_icons.parts import *

LUCIDE = 'calendar-x'
CATEGORY = 'people'
TAGS = 'cancel, no date, remove event'
STATUS = 'approved'


def draw():
    return Icon(month(), x_mark(12, 15.9, 2.6))
