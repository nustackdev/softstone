"""The sign of the franc, in the seal of badge."""
from softstone_icons.parts import *

LUCIDE = 'badge-swiss-franc'
CATEGORY = 'status'
TAGS = 'chf, switzerland, money, price, offer, seal'
STATUS = 'approved'


def draw():
    lobe, dip = [(12, -.5, 3.9)], turn([(12, 2.6, 1.2)], 22.5)
    edge = [turn(p, 45 * k + 22.5)[0] for k in range(8) for p in (lobe, dip)]
    return Icon(
        body(edge),
        line((10.2, 18.1), (10.2, 7.5, 0.8), (15.5, 7.5)), line((10.2, 11.5), (14.6, 11.5)),
        line((7.8, 15.5), (13.8, 15.5)),
    )
