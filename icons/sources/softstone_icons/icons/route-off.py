"""Off: route struck through. What lies below the slash leans on it, the white runs along its upper side only.
Both stops stay whole."""
from softstone_icons.parts import *

LUCIDE = 'route-off'
CATEGORY = 'arrows'
TAGS = 'no way, no directions, blocked, lost'
STATUS = 'approved'


def draw():
    return Icon(
        line((5.2, 19.2), (19, 19.2)),
        line((21, 16.6), (21, 12, (3.6, 4.4)), (3, 12, (4.4, 3.6)), (3, 4.8, (3.6, 4.4)), (18.8, 4.8)),
        [[clear(round_form(x, y, 2.6)), body(round_form(x, y, 3.6))] for x, y in ((5.2, 19.2), (18.8, 4.8))],
        clear([(0, 0), (24, 24), (25.9, 22.1), (1.9, -1.9)]), clear(box(13, 10, 16.6, 13.4, 0)),
        clear(box(3, 2, 8.2, 6, 0)), clear(box(0, 2, 5, 8.2, 0)), line((2.6, 2.6), (21.4, 21.4), ink=True),
    )
