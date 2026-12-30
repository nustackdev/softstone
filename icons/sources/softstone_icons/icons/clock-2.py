"""The body and the long hand of `clock`, the short hand at two."""
from softstone_icons.parts import *

LUCIDE = 'clock-2'
CATEGORY = 'people'
TAGS = 'time, hour, two o\'clock, schedule'
STATUS = 'approved'


def draw():
    return Icon(circle(), line((12, 6.2), (12, 13, 1.4), (16.61, 10.6)))
