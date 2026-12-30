"""Off: the umbrella, struck through. Its hook turns to the left, away from the slash."""
from softstone_icons.parts import *

LUCIDE = 'umbrella-off'
CATEGORY = 'things'
TAGS = 'no rain, uninsured, unprotected, no cover'
STATUS = 'approved'
ALLOWED = {'thick': 'rim, stick and slash meet in one point'}


def draw():
    return Icon(
        body(mirror([(1, 14, 1.3), (3.2, 3, (8.6, 8.2))])),
        line((12, 1.4), (12, 4.6), ink=True),
        line((12, 13.4), (12, 21.6, 2.8), (6.6, 21.6, 2.8), (6.6, 18.2), ink=True),
        clear([(0, 0), (24, 24), (25.9, 22.1), (1.9, -1.9)]),
        line((2.6, 2.6), (21.4, 21.4), ink=True),
    )
