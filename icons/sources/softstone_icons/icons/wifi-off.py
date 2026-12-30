"""Off: of the three waves of wifi the small one leans on the slash, the two others go on behind it, with white
between."""
from softstone_icons.parts import *

LUCIDE = 'wifi-off'
CATEGORY = 'code'
TAGS = 'no network, offline, disconnected, no internet'
STATUS = 'approved'


def draw():
    return Icon(
        line((4.2, 13.3), (12, 8, 9.4), (19.8, 13.3), heavy=2.4), clear(box(0, 7, 15.4, 16, 0)),
        line((1.5, 9.4), (12, 2.7, 12.3), (22.5, 9.4), heavy=2.4),
        clear([(0, 0), (24, 24), (0, 24)]), clear([(0, 0), (24, 24), (26, 22), (2, -2)]),
        line((7.6, 16.9), (10.4, 14.4, 2.4), (13.9, 13.9), heavy=2.4),
        dot(12, 20.2, 1.9), line((2.6, 2.6), (21.4, 21.4), heavy=2.4), sign=True,
    )
