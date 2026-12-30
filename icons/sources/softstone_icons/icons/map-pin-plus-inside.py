"""The pin of map-pin with a plus in place of the hole."""
from softstone_icons.parts import *

LUCIDE = 'map-pin-plus-inside'
CATEGORY = 'things'
TAGS = 'add place, new location, drop pin'
STATUS = 'approved'


def draw():
    return Icon(
        body(mirror([(12, 24.6, 5.2), (2.8, 13.4, (6.8, 3.4)), (2.8, 1, (9, 9.2))])),
        plus_mark(12, 10.2, 3.8),
    )
