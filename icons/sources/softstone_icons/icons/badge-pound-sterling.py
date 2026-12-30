"""The sign of the pound, in the seal of badge."""
from softstone_icons.parts import *

LUCIDE = 'badge-pound-sterling'
CATEGORY = 'status'
TAGS = 'gbp, britain, money, price, offer, seal'
STATUS = 'approved'


def draw():
    lobe, dip = [(12, -.5, 3.9)], turn([(12, 2.6, 1.2)], 22.5)
    edge = [turn(p, 45 * k + 22.5)[0] for k in range(8) for p in (lobe, dip)]
    return Icon(
        body(edge),
        line((15.9, 8.9), (14.2, 7.2, 1.4), (10.2, 7.2, (2.8, 3.4)), (10.2, 16.5)), line((8.2, 16.5), (15.7, 16.5)),
        line((7.8, 12.2), (14, 12.2)),
    )
