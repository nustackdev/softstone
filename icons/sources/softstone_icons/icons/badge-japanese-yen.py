"""The sign of the yen, in the seal of badge."""
from softstone_icons.parts import *

LUCIDE = 'badge-japanese-yen'
CATEGORY = 'status'
TAGS = 'jpy, yuan, cny, money, price, offer, seal'
STATUS = 'approved'


def draw():
    lobe, dip = [(12, -.5, 3.9)], turn([(12, 2.6, 1.2)], 22.5)
    edge = [turn(p, 45 * k + 22.5)[0] for k in range(8) for p in (lobe, dip)]
    return Icon(
        body(edge),
        line((8.6, 6.7), (12, 10.8), (15.4, 6.7)), line((12, 10.4), (12, 18.25)), line((8.7, 12.4), (15.3, 12.4)),
        line((8.7, 16.2), (15.3, 16.2)),
    )
