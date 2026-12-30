"""A calendar with a minus in the clear corner. In `calendar-minus` it stands in the middle."""
from softstone_icons.parts import *

LUCIDE = 'calendar-minus-2'
CATEGORY = 'people'
TAGS = 'remove event, less, delete date'
STATUS = 'approved'


def draw():
    return Icon(month(), badge('minus'))
