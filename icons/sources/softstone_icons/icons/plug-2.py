"""Two prongs on a wide rim, a round cup below it and a cord."""
from softstone_icons.parts import *

LUCIDE = 'plug-2'
CATEGORY = 'code'
TAGS = 'power, electricity, connect, socket'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(5, 7, 19, 18.4, 0, 0, 6.6, 6.6)), line((2.8, 8), (21.2, 8), ink=True),
        line((8.25, 1.5), (8.25, 7.5), ink=True), line((15.75, 1.5), (15.75, 7.5), ink=True),
        line((12, 17.4), (12, 22.8), ink=True),
    )
