"""The body and the long hand of `clock`, the short hand at seven."""
from softstone_icons.parts import *

LUCIDE = 'clock-7'
CATEGORY = 'people'
TAGS = 'time, hour, seven o\'clock, schedule'
STATUS = 'approved'


def draw():
    return Icon(circle(), line((12, 6.2), (12, 13, 1.4), (9.4, 17.5)))
