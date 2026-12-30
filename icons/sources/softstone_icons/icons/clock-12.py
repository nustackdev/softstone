"""The body of `clock`. Both hands lie on one line, so only the long one is seen."""
from softstone_icons.parts import *

LUCIDE = 'clock-12'
CATEGORY = 'people'
TAGS = 'time, hour, twelve o\'clock, schedule'
STATUS = 'approved'


def draw():
    return Icon(circle(), line((12, 6.2), (12, 13)))
