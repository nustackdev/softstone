"""The sign of the lira, with one bar, as there is no room for two, in the seal of badge."""
from softstone_icons.parts import *

LUCIDE = 'badge-turkish-lira'
CATEGORY = 'status'
TAGS = 'try, turkey, money, price, offer, seal'
STATUS = 'approved'


def draw():
    lobe, dip = [(12, -.5, 3.9)], turn([(12, 2.6, 1.2)], 22.5)
    edge = [turn(p, 45 * k + 22.5)[0] for k in range(8) for p in (lobe, dip)]
    return Icon(
        body(edge),
        line((10, 6.2), (10, 16.8, 0.8), (16.2, 16.8, (5.6, 4.4)), (16.2, 12.2)), line((7, 12), (14.2, 8.4)),
    )
