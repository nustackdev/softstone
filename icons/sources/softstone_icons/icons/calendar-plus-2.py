"""A calendar with a plus in the clear corner. In `calendar-plus` it stands in the middle."""
from softstone_icons.parts import *

LUCIDE = 'calendar-plus-2'
CATEGORY = 'people'
TAGS = 'new event, add date, book'
STATUS = 'approved'


def draw():
    return Icon(month(), badge('plus'))
