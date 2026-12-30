"""The body of `clock`. Both hands make one line, the short one below the middle."""
from softstone_icons.parts import *

LUCIDE = 'clock-6'
CATEGORY = 'people'
TAGS = 'time, hour, six o\'clock, schedule'
STATUS = 'approved'


def draw():
    return Icon(circle(), line((12, 6.2), (12, 18.2)))
