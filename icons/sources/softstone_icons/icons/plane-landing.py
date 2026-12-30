"""A plane from the side with its nose down, over the runway."""
from softstone_icons.parts import *

LUCIDE = 'plane-landing'
CATEGORY = 'things'
TAGS = 'arrival, airport, flight, travel'
STATUS = 'approved'


def draw():
    def climb(points):
        return turn(move(points, 11.9, 11.3), 25, 11.9, 11.3)
    return Icon(
        line(*climb([(-8.6, 0), (-11.8, -5.8)]), ink=True),
        body(climb([(-10.8, -2.2, 1.4), (-2.6, -2.2, 1), (-6.6, -8.6, 1.8), (0, -8.6, 1.8), (5, -2.2, 1),
                    (10.4, -2.2, (2, 2.4)), (11.2, 3.4, (2.4, 3.4)), (-8, 3.4, 3)])),
        line((1.5, 21.6), (22.5, 21.6), ink=True),
    )
