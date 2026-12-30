"""A plain sheet whose upper side is an arrow to the right. All of it is 2.4 when filled, or the head clots."""
from softstone_icons.parts import *

LUCIDE = 'rotate-cw-square'
CATEGORY = 'arrows'
TAGS = 'turn right, orientation, screen'
STATUS = 'approved'


def draw():
    return Icon(
        line((3, 11.4), (3, 5.6, FIRM), (12.1, 5.6), heavy=2.4),
        line((9.2, 1.8), (13, 5.6, 2.4), (9.2, 9.4), heavy=2.4),
        line((16.8, 5.6), (21, 5.6, FIRM), (21, 21.6, 6), (3, 21.6, FIRM), (3, 15.2), heavy=2.4), sign=True,
    )
