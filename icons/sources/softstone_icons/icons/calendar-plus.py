"""A calendar with a plus in the middle of its lower field."""
from softstone_icons.parts import *

LUCIDE = 'calendar-plus'
CATEGORY = 'people'
TAGS = 'new event, add date, book'
STATUS = 'approved'


def draw():
    return Icon(month(), plus_mark(12, 15.8, 3.2))
