"""A small pin that stands on a sheet. Its hole is a dot, a ring would clot."""
from softstone_icons.parts import *

LUCIDE = 'map-pinned'
CATEGORY = 'things'
TAGS = 'location, on the map, saved place, address'
STATUS = 'approved'


def draw():
    return Icon(
        body([(3.7, 13.4, 1.8), (20.3, 13.4, 1.8), (22.9, 22.8, 2.4), (1.1, 22.8, 2.4)]),
        over(body(mirror([(12, 18.6, 3.4), (5.7, 9.4, (4.6, 2.4)), (5.7, 1, (6.2, 6.3))]))),
        dot(12, 7.4, 1.8),
    )
