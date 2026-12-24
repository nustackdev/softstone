"""A calendar with an x in the clear corner."""
from nuglyph.parts import *

LUCIDE = 'calendar-x'
CATEGORY = 'people'
TAGS = 'cancel, no date, remove event'
STATUS = 'draft'


def draw():
    return Icon(month(), badge('x', top=13.4))
