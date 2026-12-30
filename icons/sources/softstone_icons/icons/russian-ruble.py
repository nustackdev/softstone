"""A P whose bowl runs out to the left of the stem, and a short bar below."""
from softstone_icons.parts import *

LUCIDE = 'russian-ruble'
CATEGORY = 'life'
TAGS = 'rub, russia, money, currency, price'
STATUS = 'approved'


def draw():
    return Icon(
        line((8.8, 22), (8.8, 3, 0.8), (18.8, 3, (5.4, 4.4)), (18.8, 12, (4.4, 5.4)), (4.8, 12)),
        line((4.8, 16.6), (14.8, 16.6)),
        sign=True,
    )
