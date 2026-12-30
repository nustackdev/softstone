"""The slip of `receipt` with the sign of the indian rupee."""
from softstone_icons.parts import *

LUCIDE = 'receipt-indian-rupee'
CATEGORY = 'life'
TAGS = 'inr, india, money, price, bill, invoice, payment'
STATUS = 'approved'
ALLOWED = {'thin': 'filled, 1.6 of dark stands between the three white strokes; at 2 the leg becomes a stub'}


def draw():
    return Icon(
        body([(3, 1.2, FIRM), (21, 1.2, FIRM), (21, 20.8, .9), (18, 23.2, 1), (15, 20.8, 1), (12, 23.2, 1),
              (9, 20.8, 1), (6, 23.2, 1), (3, 20.8, .9)]),
        line((8.5, 6.1), (15.5, 6.1)), line((8.2, 9.6), (15.8, 9.6)),
        line((9.4, 6.1), (13.8, 6.1, (3, 3.5)), (13.8, 13.1, (3.6, 3)), (7.8, 13.1)),
        line((8.4, 13.1), (14.1, 16.6)),
    )
