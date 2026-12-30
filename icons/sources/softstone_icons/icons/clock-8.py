"""The body and the long hand of `clock`, the short hand at eight."""
from softstone_icons.parts import *

LUCIDE = 'clock-8'
CATEGORY = 'people'
TAGS = 'time, hour, eight o\'clock, schedule'
STATUS = 'approved'


def draw():
    return Icon(circle(), line((12, 6.2), (12, 13, 1.4), (7.39, 15.4)))
