"""A door that stands open in its frame, with a knob."""
from softstone_icons.parts import *

LUCIDE = 'door-open'
CATEGORY = 'life'
TAGS = 'enter, exit, room, entrance'
STATUS = 'approved'


def draw():
    return Icon(
        line((11, 4), (5.6, 4, 2.6), (5.6, 20.4)),
        line((1.4, 20.4), (11, 20.4)), line((18, 20.4), (22.6, 20.4)),
        body([(10, 1.2, 2), (20.2, 3.8, 2.4), (20.2, 20.8, 1.2), (10, 23, 1.4)]),
        dot(14.9, 12.2, 1.3),
    )
