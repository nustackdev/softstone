"""Seen from above, on its way to the upper right: a hull, two swept wings and the same wings smaller as a tail."""
from softstone_icons.parts import *

LUCIDE = 'plane'
CATEGORY = 'things'
TAGS = 'flight, travel, airport, trip'
STATUS = 'approved'


def draw():
    half = [(0, 8.8, 1), (-5.2, 11.1, 1.5), (-5.2, 5.3, 1.5), (-2.8, 3.8, .8), (-2.8, 1.4, 1), (-10.6, 3.6, 1.8),
            (-10.6, -1.4, 1.8), (-2.8, -6.2, 1.2), (-2.8, -14.3, (6, 2.8))]
    shape = turn(move(mirror(half, 0), 12, 12), 45)
    return Icon(body(shape, white=grow(shape, -LINE, 1.2)))
