"""The slip of `receipt` with the sign of the cent."""
from softstone_icons.parts import *

LUCIDE = 'receipt-cent'
CATEGORY = 'life'
TAGS = 'coin, change, money, price, bill, invoice, payment'
STATUS = 'approved'


def draw():
    return Icon(
        body([(3, 1.2, FIRM), (21, 1.2, FIRM), (21, 20.8, .9), (18, 23.2, 1), (15, 20.8, 1), (12, 23.2, 1),
              (9, 20.8, 1), (6, 23.2, 1), (3, 20.8, .9)]),
        line((16.2, 8.9), (14.6, 7.3, 1.4), (8, 7.3, (4, 3.6)), (8, 14.5, (3.6, 4)), (14.6, 14.5, 1.4), (16.2, 12.9)),
        line((12, 4.8), (12, 7.3)), line((12, 14.5), (12, 17)),
    )
