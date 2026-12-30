"""The pin of map-pin, moved to the left, with a check in the lower right corner. The hole is a little smaller, so
the clear corner stays away from it."""
from softstone_icons.parts import *

LUCIDE = 'map-pin-check'
CATEGORY = 'things'
TAGS = 'arrived, visited, address confirmed'
STATUS = 'approved'


def draw():
    return Icon(
        body(move(mirror([(12, 24.6, 5.2), (2.8, 13.4, (6.8, 3.4)), (2.8, 1, (9, 9.2))]), -1.8, 0)),
        hole(round_form(10.2, 9.8, 3.7)),
        badge('check', 12.9, 14.1),
        opening([(11.2, 17), (14.8, 17), (14.8, 22.6), (11.2, 19.6)]),      # a square end beside the point
    )
