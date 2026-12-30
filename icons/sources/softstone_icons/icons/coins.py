"""One true round coin in front of another. Both carry a 1, only the front one has room for its flag."""
from softstone_icons.parts import *

LUCIDE = 'coins'
CATEGORY = 'life'
TAGS = 'money, payment, cost, credits'
STATUS = 'approved'
CURVE = 'coins are round, with our curve they are tiles'


def draw():
    return Icon(
        body(wheel(16, 16, 6.8)),
        over(body(wheel(8.4, 8.4, 7.2))),
        line((6.4, 7), (8.8, 5.7, .6), (8.8, 11.6)),
        line((17.2, 14.5), (17.2, 18.5)),
    )
