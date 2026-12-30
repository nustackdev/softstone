"""A clock whose right side is open for the line and the dot of an alert."""
from softstone_icons.parts import *

LUCIDE = 'clock-alert'
CATEGORY = 'people'
TAGS = 'late, overdue, deadline, warning'
STATUS = 'approved'


def draw():
    return Icon(circle(), clear(box(17.4, 9.4, 27, 27, 0)), line((11.4, 6.2), (11.4, 12.6, 1.3), (14.6, 14.4)),
                line((20.4, 11.2), (20.4, 17.2), ink=True), dot(20.4, 21, ink=True))
