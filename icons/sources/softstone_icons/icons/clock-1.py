"""The body and the long hand of `clock`, the short hand at one.
It leans out a little more than on a real dial, or the white between the hands is lost."""
from softstone_icons.parts import *

LUCIDE = 'clock-1'
CATEGORY = 'people'
TAGS = 'time, hour, one o\'clock, schedule'
STATUS = 'approved'


def draw():
    return Icon(circle(), line((12, 6.2), (12, 13.2, .9), (15.01, 9.66)))
