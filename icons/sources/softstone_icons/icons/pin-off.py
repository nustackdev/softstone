"""Off: the tack of pin, struck through. Its foot leans on the slash, the white runs along its upper side only."""
from softstone_icons.parts import *

LUCIDE = 'pin-off'
CATEGORY = 'layout'
TAGS = 'unpin, detach, release, thumbtack'
STATUS = 'approved'


def draw():
    return Icon(
        body(mirror([(3.6, 17, 1.4), (3.6, 13.4, 2), (7.6, 10.6, (2.4, 3)), (7.6, 1.5, .3)])),
        line((5.6, 2.5), (18.4, 2.5), ink=True), line((12, 16), (12, 22.8), ink=True),
        clear([(0, 0), (24, 24), (25.9, 22.1), (1.9, -1.9)]),
        clear(box(0, 0, 8.6, 5, 0)), opening(box(7, 3.5, 9.8, 9, 0)), clear([(12, 10), (30, 10), (30, 28)]),
        line((2.6, 2.6), (21.4, 21.4), ink=True),
    )
