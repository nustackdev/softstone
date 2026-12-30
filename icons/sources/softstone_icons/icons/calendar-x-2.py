"""A calendar with an x in the clear corner. In `calendar-x` it stands in the middle."""
from softstone_icons.parts import *

LUCIDE = 'calendar-x-2'
CATEGORY = 'people'
TAGS = 'cancel, no date, remove event'
STATUS = 'approved'


def draw():
    return Icon(month(), badge('x'))
