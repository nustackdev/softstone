"""The pin of map-pin with an x in place of the hole."""
from softstone_icons.parts import *

LUCIDE = 'map-pin-x-inside'
CATEGORY = 'things'
TAGS = 'remove place, wrong address, no location'
STATUS = 'approved'


def draw():
    return Icon(
        body(mirror([(12, 24.6, 5.2), (2.8, 13.4, (6.8, 3.4)), (2.8, 1, (9, 9.2))])),
        x_mark(12, 10.2, 3),
    )
