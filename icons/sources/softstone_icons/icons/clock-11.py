"""The body and the long hand of `clock`, the short hand at eleven.
It leans out a little more than on a real dial, or the white between the hands is lost."""
from softstone_icons.parts import *

LUCIDE = 'clock-11'
CATEGORY = 'people'
TAGS = 'time, hour, eleven o\'clock, schedule'
STATUS = 'approved'


def draw():
    return Icon(circle(), line((12, 6.2), (12, 13.2, .9), (8.99, 9.66)))
