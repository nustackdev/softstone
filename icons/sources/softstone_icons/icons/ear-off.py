"""Off: `ear` under the slash. White on both sides, so its shell stays open."""
from softstone_icons.parts import *

LUCIDE = 'ear-off'
CATEGORY = 'people'
TAGS = 'deaf, mute, silent, hearing'
STATUS = 'approved'


def draw():
    return Icon(
        body([(5.2, 22.8, (4, 3)), (6.4, 15.2, 1.8), (3.6, 11.4, 2), (3.6, 1.2, (7, 8)), (20.6, 1.2, (8, 9)),
              (19.8, 15, (5, 3.6)), (13.6, 22.8, (4.2, 4))]),
        line((12.2, 6), (15.4, 6, 2.4), (15.4, 8.6)),
        clear([(-1.8, 1.8), (1.8, -1.8), (25.8, 22.2), (22.2, 25.8)]),
        line((2.6, 2.6), (21.4, 21.4), ink=True),
    )
