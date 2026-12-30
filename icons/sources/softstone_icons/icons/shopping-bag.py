"""A bag that widens to its foot. The handle hangs over the upper edge and ends in front, as white slots when filled."""
from softstone_icons.parts import *

LUCIDE = 'shopping-bag'
CATEGORY = 'life'
TAGS = 'buy, shop, store, purchase, order'
STATUS = 'approved'


def draw():
    handle = [(8, 12), (8, 2.4, 4), (16, 2.4, 4), (16, 12)]
    return Icon(
        body([(3.6, 7, 2.2), (20.4, 7, 2.2), (21.8, 22.5, 4.4), (2.2, 22.5, 4.4)]),
        line(*handle, ink=True),
        [seam((x, 9.6), (x, 12.4), longer=0) for x in (8, 16)],
    )
