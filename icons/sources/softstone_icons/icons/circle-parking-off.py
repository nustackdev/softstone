"""No parking: the P of `circle-parking`, whole, in front of the slash. The slash rises to the right: the usual one is
the leg that makes an R of the P."""
from softstone_icons.parts import *

LUCIDE = 'circle-parking-off'
CATEGORY = 'status'
TAGS = 'no parking, car, forbidden, sign'
STATUS = 'approved'


def draw():
    white = [(23.2, -2.8), (26.8, .8), (.8, 26.8), (-2.8, 23.2)]
    return Icon(
        circle(), clear(white), line((21.9, 2.1), (2.1, 21.9), ink=True),
        over(line((9.2, 16.8), (9.2, 7.6, .8), (14.8, 7.6, (3.2, 2.4)), (14.8, 12.6, (2.4, 3.2)), (9.2, 12.6))),
    )
