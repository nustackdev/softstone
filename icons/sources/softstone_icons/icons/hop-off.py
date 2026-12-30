"""Off: the hop cone, struck through. The lower half leans on the slash, the white runs along its upper side only."""
from softstone_icons.parts import *

LUCIDE = 'hop-off'
CATEGORY = 'things'
TAGS = 'no beer, alcohol free, hops, brewing'
STATUS = 'approved'


def draw():
    return Icon(
        line((12, 1.2), (12, 5), ink=True),
        body(mirror([(12, 23.6, 3), (4, 19.4, 3.4), (1.9, 12.4, 3.4), (3.8, 3.2, (5.4, 5.4))])),
        line((3.4, 10.2), (10.2, 10.2)), line((12.2, 10.2), (20.6, 10.2)),
        clear([(0, 0), (24, 24), (25.9, 22.1), (1.9, -1.9)]),
        line((2.6, 2.6), (21.4, 21.4), ink=True),
    )
