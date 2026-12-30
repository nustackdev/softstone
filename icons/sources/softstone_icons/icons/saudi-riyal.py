"""Two stems over slanted bars. Each stem runs out into a bar at its foot, the left one to the left."""
from softstone_icons.parts import *

LUCIDE = 'saudi-riyal'
CATEGORY = 'life'
TAGS = 'sar, saudi arabia, money, currency, price'
STATUS = 'approved'


def draw():
    return Icon(
        line((9.6, 1.8), (9.6, 17.9, 2.4), (3, 19.33)), line((14.4, 3.6), (14.4, 16.3, 1.4), (21, 14.87)),
        line((3, 13.9), (21, 10)), line((14.4, 21.2), (21, 19.77)),
        sign=True,
    )
