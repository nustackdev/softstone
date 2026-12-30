"""The two lines of equal as waves, one bend up and one bend down."""
from softstone_icons.parts import *

LUCIDE = 'equal-approximately'
CATEGORY = 'signs'
TAGS = 'almost equal, about, similar, roughly, math'
STATUS = 'approved'


def draw():
    return Icon([line((4, y + 1.4), (8, y - 2.2, 4.4), (16, y + 2.2, 4.4), (20, y - 1.4)) for y in (8.3, 15.7)],
                sign=True)
