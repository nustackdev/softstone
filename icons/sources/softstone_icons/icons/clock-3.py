"""The body and the long hand of `clock`, the short hand at three."""
from softstone_icons.parts import *

LUCIDE = 'clock-3'
CATEGORY = 'people'
TAGS = 'time, hour, three o\'clock, schedule'
STATUS = 'approved'


def draw():
    return Icon(circle(), line((12, 6.2), (12, 13, 1.4), (17.2, 13)))
