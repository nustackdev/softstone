"""The heart with the line of a pulse. When filled it stops before both edges, so the heart stays whole."""
from softstone_icons.parts import *

LUCIDE = 'heart-pulse'
CATEGORY = 'life'
TAGS = 'health, heartbeat, medical, cardio, fitness'
STATUS = 'approved'


def draw():
    return Icon(
        body(mirror([(12, 23.4, 3.6), (1.1, 12, (8, 2.8)), (1, 4.4, (4.7, 4)), (7.4, 2, (2.8, 3.2)), (12, 6.2, .9)])),
        line((2.6, 12), (8, 12, .9), (9.8, 9.7, 1.1), (13, 16, 1.2), (14.8, 12, .9), (21.4, 12), hinge=(2.4, 2.4)),
    )
