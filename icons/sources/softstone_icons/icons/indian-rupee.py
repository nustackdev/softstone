"""Two bars, a bowl that hangs on the upper one, and a leg that runs down to the right."""
from softstone_icons.parts import *

LUCIDE = 'indian-rupee'
CATEGORY = 'life'
TAGS = 'inr, india, money, currency, price'
STATUS = 'approved'


def draw():
    return Icon(
        line((5.4, 3), (18.6, 3)), line((5.4, 8), (18.6, 8)),
        line((8, 3), (15, 3, (4.6, 5)), (15, 13, (5, 4.6)), (5.6, 13)), line((6.4, 13), (15.2, 21.2)),
        sign=True,
    )
