"""The body and the long hand of `clock`, the short hand at nine."""
from softstone_icons.parts import *

LUCIDE = 'clock-9'
CATEGORY = 'people'
TAGS = 'time, hour, nine o\'clock, schedule'
STATUS = 'approved'


def draw():
    return Icon(circle(), line((12, 6.2), (12, 13, 1.4), (6.8, 13)))
