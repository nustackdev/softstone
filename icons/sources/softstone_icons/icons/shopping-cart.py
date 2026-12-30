"""A basket that hangs on its handle, over two wheels."""
from softstone_icons.parts import *

LUCIDE = 'shopping-cart'
CATEGORY = 'life'
TAGS = 'buy, shop, checkout, store, trolley'
STATUS = 'approved'


def draw():
    return Icon(
        body([(4.9, 6, .6), (22.9, 6, 2.4), (20.6, 16.8, 4), (7.2, 16.8, 4)]),
        line((1.2, 2.4), (5.15, 2.4, 1.8), (6.6, 9.2), ink=True),
        dot(9.6, 20.9, 2), dot(18.2, 20.9, 2),
    )
