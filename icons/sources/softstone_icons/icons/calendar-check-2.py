"""A calendar with a check in the clear corner. In `calendar-check` it stands in the middle."""
from softstone_icons.parts import *

LUCIDE = 'calendar-check-2'
CATEGORY = 'people'
TAGS = 'done, booked, confirmed date, event'
STATUS = 'approved'


def draw():
    return Icon(month(), badge('check'))
