"""The sign of the ruble, in the seal of badge."""
from softstone_icons.parts import *

LUCIDE = 'badge-russian-ruble'
CATEGORY = 'status'
TAGS = 'rub, russia, money, price, offer, seal'
STATUS = 'approved'


def draw():
    lobe, dip = [(12, -.5, 3.9)], turn([(12, 2.6, 1.2)], 22.5)
    edge = [turn(p, 45 * k + 22.5)[0] for k in range(8) for p in (lobe, dip)]
    return Icon(
        body(edge),
        line((10.2, 18.1), (10.2, 7.5, 0.8), (15.7, 7.5, (2.8, 2)), (15.7, 11.7, (2, 2.8)), (7.6, 11.7)),
        line((7.6, 15.7), (13.8, 15.7)),
    )
