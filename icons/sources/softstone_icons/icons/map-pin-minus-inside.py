"""The pin of map-pin with a minus in place of the hole."""
from softstone_icons.parts import *

LUCIDE = 'map-pin-minus-inside'
CATEGORY = 'things'
TAGS = 'remove place, delete location'
STATUS = 'approved'


def draw():
    return Icon(
        body(mirror([(12, 24.6, 5.2), (2.8, 13.4, (6.8, 3.4)), (2.8, 1, (9, 9.2))])),
        minus_mark(12, 10.2, 3.8),
    )
