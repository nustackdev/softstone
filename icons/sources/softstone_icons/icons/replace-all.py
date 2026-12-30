"""One arrow into a row of three. The boxes share their sides, so each keeps an open middle."""
from softstone_icons.parts import *

LUCIDE = 'replace-all'
CATEGORY = 'writing'
TAGS = 'swap, exchange, every, search'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 15, 22.5, 22.5, 2.4)),
        line((8.83, 15), (8.83, 22.5), filled=((8.17, 15), (8.17, 22.5))),
        line((15.17, 15), (15.17, 22.5), filled=((15.83, 15), (15.83, 22.5))),
        line((21.6, 2.5), (12, 2.5, 4.6), (12, 11.4), filled=((21.6, 2.7), (12, 2.7, 4.6), (12, 11.4)), heavy=2.4),
        line((7.4, 7.3), (12, 11.8, 2.5), (16.6, 7.3), heavy=2.4),
    )
