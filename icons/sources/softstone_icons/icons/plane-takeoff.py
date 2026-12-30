"""A plane from the side with its nose up, over the runway."""
from softstone_icons.parts import *

LUCIDE = 'plane-takeoff'
CATEGORY = 'things'
TAGS = 'departure, airport, flight, travel'
STATUS = 'approved'


def draw():
    def climb(points):
        return turn(move(points, 12.4, 11.6), -25, 12.4, 11.6)
    return Icon(
        line(*climb([(-8.6, 0), (-9.8, -4.6)]), ink=True),
        body(climb([(-10.4, -2.2, 1.4), (-0.6, -2.2, 1), (-4.2, -8.6, 1.8), (2.2, -8.6, 1.8), (6.8, -2.2, 1),
                    (10.2, -2.2, (2, 2.4)), (10.8, 3.4, (2.4, 3.4)), (-8, 3.4, 3)])),
        line((1.5, 21.6), (22.5, 21.6), ink=True),
    )
