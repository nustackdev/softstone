"""The slip of `receipt` with the sign of the pound."""
from softstone_icons.parts import *

LUCIDE = 'receipt-pound-sterling'
CATEGORY = 'life'
TAGS = 'gbp, britain, money, price, bill, invoice, payment'
STATUS = 'approved'


def draw():
    return Icon(
        body([(3, 1.2, FIRM), (21, 1.2, FIRM), (21, 20.8, .9), (18, 23.2, 1), (15, 20.8, 1), (12, 23.2, 1),
              (9, 20.8, 1), (6, 23.2, 1), (3, 20.8, .9)]),
        line((15.9, 7.8), (14.2, 6.1, 1.4), (10.2, 6.1, (2.8, 3.4)), (10.2, 15.4)), line((8.2, 15.4), (15.7, 15.4)),
        line((7.8, 11.1), (14, 11.1)),
    )
