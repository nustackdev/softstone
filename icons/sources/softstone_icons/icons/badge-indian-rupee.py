"""The sign of the indian rupee, in the seal of badge."""
from softstone_icons.parts import *

LUCIDE = 'badge-indian-rupee'
CATEGORY = 'status'
TAGS = 'inr, india, money, price, offer, seal'
STATUS = 'approved'
ALLOWED = {'thin': 'filled, 1.6 of dark stands between the three white strokes; at 2 the leg becomes a stub'}


def draw():
    lobe, dip = [(12, -.5, 3.9)], turn([(12, 2.6, 1.2)], 22.5)
    edge = [turn(p, 45 * k + 22.5)[0] for k in range(8) for p in (lobe, dip)]
    return Icon(
        body(edge),
        line((8.5, 7.2), (15.5, 7.2)), line((8.2, 10.7), (15.8, 10.7)),
        line((9.4, 7.2), (13.8, 7.2, (3, 3.5)), (13.8, 14.2, (3.6, 3)), (7.8, 14.2)),
        line((8.4, 14.2), (14.1, 17.7)),
    )
