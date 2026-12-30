"""The sign of the cent, in the seal of badge."""
from softstone_icons.parts import *

LUCIDE = 'badge-cent'
CATEGORY = 'status'
TAGS = 'coin, change, money, price, offer, seal'
STATUS = 'approved'


def draw():
    lobe, dip = [(12, -.5, 3.9)], turn([(12, 2.6, 1.2)], 22.5)
    edge = [turn(p, 45 * k + 22.5)[0] for k in range(8) for p in (lobe, dip)]
    return Icon(
        body(edge),
        line((16.2, 10), (14.6, 8.4, 1.4), (8, 8.4, (4, 3.6)), (8, 15.6, (3.6, 4)), (14.6, 15.6, 1.4), (16.2, 14)),
        line((12, 5.9), (12, 8.4)), line((12, 15.6), (12, 18.1)),
    )
