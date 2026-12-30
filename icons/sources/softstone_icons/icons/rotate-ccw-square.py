"""A plain sheet whose upper side is an arrow to the left. All of it is 2.4 when filled, or the head clots."""
from softstone_icons.parts import *

LUCIDE = 'rotate-ccw-square'
CATEGORY = 'arrows'
TAGS = 'turn left, orientation, screen'
STATUS = 'approved'


def draw():
    return Icon(
        line((21, 11.4), (21, 5.6, FIRM), (11.9, 5.6), heavy=2.4),
        line((14.8, 1.8), (11, 5.6, 2.4), (14.8, 9.4), heavy=2.4),
        line((7.2, 5.6), (3, 5.6, FIRM), (3, 21.6, FIRM), (21, 21.6, 6), (21, 15.2), heavy=2.4), sign=True,
    )
