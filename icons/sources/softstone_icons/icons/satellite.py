"""A body between two panels on a slant, its feed at the upper right and one wave at the lower left."""
from softstone_icons.parts import *

LUCIDE = 'satellite'
CATEGORY = 'things'
TAGS = 'space, gps, orbit, communication, signal'
STATUS = 'approved'


def draw():
    def slant(points):
        return turn(move(points, 13, 11), 45, 13, 11)

    return Icon(
        body(slant(box(-2.9, -4.5, 2.9, 4.5, 1.8))),
        body(slant(box(-11.5, -3.2, -4.6, 3.2, 1.6))), body(slant(box(4.6, -3.2, 11.5, 3.2, 1.6))),
        line(*slant([(-5.6, 0), (-1.9, 0)]), ink=True), line(*slant([(1.9, 0), (5.6, 0)]), ink=True),
        line(*slant([(0, -3.5), (0, -8)]), ink=True),
        line((2.6, 15.8), (8.2, 15.8, 5.2), (8.2, 21.4), heavy=2.4),
    )
