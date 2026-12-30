"""The body and the long hand of `clock`, the short hand at five."""
from softstone_icons.parts import *

LUCIDE = 'clock-5'
CATEGORY = 'people'
TAGS = 'time, hour, five o\'clock, schedule'
STATUS = 'approved'


def draw():
    return Icon(circle(), line((12, 6.2), (12, 13, 1.4), (14.6, 17.5)))
