"""A clock with a check in the clear corner."""
from softstone_icons.parts import *

LUCIDE = 'clock-check'
CATEGORY = 'people'
TAGS = 'on time, done, confirmed time'
STATUS = 'approved'


def draw():
    return Icon(circle(), badge('check', 13, 14), line((11.4, 5.4), (11.4, 10.6, 1.2), (15.6, 10.6)))
