"""A sheet with two rings across its edge."""
from softstone_icons.parts import *

LUCIDE = 'calendar'
CATEGORY = 'people'
TAGS = 'date, month, day, plan, schedule'
STATUS = 'approved'


def draw():
    return Icon(month())
