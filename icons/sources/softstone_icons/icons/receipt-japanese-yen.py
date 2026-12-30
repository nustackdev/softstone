"""The slip of `receipt` with the sign of the yen."""
from softstone_icons.parts import *

LUCIDE = 'receipt-japanese-yen'
CATEGORY = 'life'
TAGS = 'jpy, yuan, cny, money, price, bill, invoice, payment'
STATUS = 'approved'


def draw():
    return Icon(
        body([(3, 1.2, FIRM), (21, 1.2, FIRM), (21, 20.8, .9), (18, 23.2, 1), (15, 20.8, 1), (12, 23.2, 1),
              (9, 20.8, 1), (6, 23.2, 1), (3, 20.8, .9)]),
        line((8.6, 5.6), (12, 9.7), (15.4, 5.6)), line((12, 9.3), (12, 17.15)), line((8.7, 11.3), (15.3, 11.3)),
        line((8.7, 15.1), (15.3, 15.1)),
    )
