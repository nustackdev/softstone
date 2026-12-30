"""The slip of `receipt` with the sign of the euro, with one bar, as there is no room for two."""
from softstone_icons.parts import *

LUCIDE = 'receipt-euro'
CATEGORY = 'life'
TAGS = 'eur, money, price, bill, invoice, payment'
STATUS = 'approved'


def draw():
    return Icon(
        body([(3, 1.2, FIRM), (21, 1.2, FIRM), (21, 20.8, .9), (18, 23.2, 1), (15, 20.8, 1), (12, 23.2, 1),
              (9, 20.8, 1), (6, 23.2, 1), (3, 20.8, .9)]),
        line((16.4, 8), (14.7, 6.3, 1.4), (8.9, 6.3, (4, 4)), (8.9, 15.5, (4, 4)), (14.7, 15.5, 1.4), (16.4, 13.8)),
        line((6.6, 10.9), (13.4, 10.9)),
    )
