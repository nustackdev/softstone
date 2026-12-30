"""A stem that hooks over to the right, one bar and a flat foot."""
from softstone_icons.parts import *

LUCIDE = 'pound-sterling'
CATEGORY = 'life'
TAGS = 'gbp, britain, uk, money, currency, price'
STATUS = 'approved'


def draw():
    return Icon(
        line((18.6, 6.6), (15.8, 3, 2.6), (9.2, 3, (5, 5.6)), (9.2, 21)), line((5.2, 21), (18.8, 21)),
        line((5.2, 12.4), (15.2, 12.4)),
        sign=True,
    )
