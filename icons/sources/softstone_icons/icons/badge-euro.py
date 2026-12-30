"""The sign of the euro, with one bar, as there is no room for two, in the seal of badge."""
from softstone_icons.parts import *

LUCIDE = 'badge-euro'
CATEGORY = 'status'
TAGS = 'eur, money, price, offer, seal'
STATUS = 'approved'


def draw():
    lobe, dip = [(12, -.5, 3.9)], turn([(12, 2.6, 1.2)], 22.5)
    edge = [turn(p, 45 * k + 22.5)[0] for k in range(8) for p in (lobe, dip)]
    return Icon(
        body(edge),
        line((16.4, 9.1), (14.7, 7.4, 1.4), (8.9, 7.4, (4, 4)), (8.9, 16.6, (4, 4)), (14.7, 16.6, 1.4), (16.4, 14.9)),
        line((6.6, 12), (13.4, 12)),
    )
