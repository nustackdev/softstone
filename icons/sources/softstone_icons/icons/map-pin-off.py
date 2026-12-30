"""Off: the pin, struck through. As in heart-off the lower part leans on the slash, the white runs along its upper
side only."""
from softstone_icons.parts import *

LUCIDE = 'map-pin-off'
CATEGORY = 'things'
TAGS = 'no location, gps off, hidden place'
STATUS = 'approved'


def draw():
    return Icon(
        body(mirror([(12, 24.6, 5.2), (2.8, 13.4, (6.8, 3.4)), (2.8, 1, (9, 9.2))])),
        hole(round_form(12, 10.2, 4.1)),
        opening([(7.2, 7.2), (15.6, 15.6), (7.2, 15.6)]),      # this half of the ring would clot beside the slash
        clear([(0, 0), (24, 24), (25.9, 22.1), (1.9, -1.9)]), clear([(1.8, -2), (6.8, -2), (6.8, 3)]),
        line((2.6, 2.6), (21.4, 21.4), ink=True),
    )
