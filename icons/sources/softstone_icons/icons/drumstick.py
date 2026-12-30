"""A full leg to the upper right on a bone with two knobs."""
from softstone_icons.parts import *

LUCIDE = 'drumstick'
CATEGORY = 'life'
TAGS = 'food, chicken, meat, leg, fried'
STATUS = 'approved'


def draw():
    def laid(points):
        return turn(points, 225, 12, 12)
    bone = dot(12, 5)       # solid in both states: too small for a white inside
    bone.points = laid([(10.4, 9.8), (10.4, 6.4, .8), (7.4, 6.4, (2, 2.4)), (7.4, 1.1, (2.8, 2)), (11, 1.1, (1.6, 1)),
                        (12, 2.7, .8), (13, 1.1, (1, 1.6)), (16.6, 1.1, (2, 2.8)), (16.6, 6.4, (2.4, 2)),
                        (13.6, 6.4, .8), (13.6, 9.8)])
    return Icon(
        bone,
        body(laid(mirror([(6.2, 22.6, (5.8, 4)), (3, 15.8, (3.4, 4.4)), (8, 8.6, (4.3, 4))]))),
    )
