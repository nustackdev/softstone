"""The body and the long hand of `clock`, the short hand at four."""
from softstone_icons.parts import *

LUCIDE = 'clock-4'
CATEGORY = 'people'
TAGS = 'time, hour, four o\'clock, schedule'
STATUS = 'approved'


def draw():
    return Icon(circle(), line((12, 6.2), (12, 13, 1.4), (16.61, 15.4)))
