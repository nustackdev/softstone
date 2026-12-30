"""No parking: `square-parking`, struck through. The bowl leans on the slash, the white runs along its other side only:
white on both would leave crumbs."""
from softstone_icons.parts import *

LUCIDE = 'square-parking-off'
CATEGORY = 'status'
TAGS = 'no parking, car, forbidden, sign'
STATUS = 'approved'


def draw():
    return Icon(
        square(),
        line((7.2, 7.2), (15.6, 7.2, (3.8, 2.85)), (15.6, 12.9, (2.85, 3.8)), (12.9, 12.9)),
        line((9.2, 13.2), (9.2, 17.2), filled=((9.2, 11), (9.2, 17.2))),
        clear([(0, 0), (24, 24), (22.1, 25.9), (-1.9, 1.9)]),
        clear(box(0, 0, 7, 6, 0)), clear(box(15.7, 15.7, 24, 24, 0)),       # square ends beside the slash
        line((2.6, 2.6), (21.4, 21.4), ink=True),
    )
