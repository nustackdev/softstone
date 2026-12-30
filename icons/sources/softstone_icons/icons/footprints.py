"""Two soles, one ahead of the other. The heel is parted from the ball."""
from softstone_icons.parts import *

LUCIDE = 'footprints'
CATEGORY = 'life'
TAGS = 'steps, walk, track, feet, shoes'
STATUS = 'approved'


def draw():
    left = [(3.5, 18.6, 2.8), (3.5, 12.6, 2.4), (.9, 7.6, 3), (3.6, 1.2, (4, 3.6)), (10.6, 1.2, (3.4, 4.4)),
            (9.3, 12, 3), (9.3, 18.6, 2.8)]
    right = [(24 - x, y + 4.2, b[::-1] if isinstance(b, tuple) else b) for x, y, b in reversed(left)]
    return Icon(
        body(left), body(right),
        line((3.2, 13.6), (9.4, 13.6)), line((14.6, 17.8), (20.8, 17.8)),
    )
