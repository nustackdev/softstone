"""A clock with a plus in the clear corner."""
from softstone_icons.parts import *

LUCIDE = 'clock-plus'
CATEGORY = 'people'
TAGS = 'add time, more time, extend'
STATUS = 'approved'


def draw():
    return Icon(circle(), badge('plus', 13.4, 13.4), line((11.4, 5.4), (11.4, 10.6, 1.2), (15.6, 10.6)))
