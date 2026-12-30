"""Round above, a soft point below."""
from softstone_icons.parts import *

LUCIDE = 'map-pin'
CATEGORY = 'things'
TAGS = 'location, place, address, marker'
STATUS = 'approved'


def draw():
    return Icon(
        body(mirror([(12, 24.6, 5.2), (2.8, 13.4, (6.8, 3.4)), (2.8, 1, (9, 9.2))])),
        hole(round_form(12, 10.2, 4.1)),
    )
