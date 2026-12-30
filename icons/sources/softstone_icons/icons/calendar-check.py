"""A calendar with a check in the middle of its lower field."""
from softstone_icons.parts import *

LUCIDE = 'calendar-check'
CATEGORY = 'people'
TAGS = 'done, booked, confirmed date, event'
STATUS = 'approved'


def draw():
    return Icon(month(), check_mark(12, 15.5, 3.4))
