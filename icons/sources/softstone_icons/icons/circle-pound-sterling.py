"""The sign of the pound in a round body: a coin."""
from softstone_icons.parts import *

LUCIDE = 'circle-pound-sterling'
CATEGORY = 'status'
TAGS = 'money, coin, price, payment, gbp, currency'
STATUS = 'approved'


def draw():
    return Icon(
        circle(),
        line((15.9, 8.5), (14.2, 6.8, 1.4), (10.2, 6.8, (2.8, 3.4)), (10.2, 16.9)), line((8.2, 16.9), (15.7, 16.9)),
        line((7.8, 12.2), (14, 12.2)),
    )
