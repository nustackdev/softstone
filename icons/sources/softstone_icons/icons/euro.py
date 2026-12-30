"""A C with bent arms and two bars, the lower one shorter."""
from softstone_icons.parts import *

LUCIDE = 'euro'
CATEGORY = 'life'
TAGS = 'money, currency, price, eur, payment'
STATUS = 'approved'


def draw():
    return Icon(
        line((20, 6), (16.8, 3, 2.6), (6.6, 3, (6.6, 5.4)), (6.6, 21, (5.4, 6.6)), (16.8, 21, 2.6), (20, 18)),
        line((2.8, 9.6), (15.4, 9.6)), line((2.8, 14.4), (13, 14.4)),
        sign=True,
    )
