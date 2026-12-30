"""The B of `bold` with two short ticks above and below, leaning as in lucide."""
from softstone_icons.parts import *

LUCIDE = 'bitcoin'
CATEGORY = 'life'
TAGS = 'btc, crypto, coin, money, currency'
STATUS = 'approved'


def draw():
    b = [(6.4, 11.6), (15.6, 11.6, (5.6, 3.5)), (15.6, 4.9, (3.4, 5.6)), (6.4, 4.9, .8), (6.4, 19.1, .8),
         (17.2, 19.1, (6.4, 3.9)), (17.2, 11.6, (3.9, 6.4)), (6.4, 11.6)]
    ticks = [[(x, y), (x, y + 2.8)] for x in (8.8, 13.6) for y in (1.7, 19.4)]
    return Icon([line(*turn(p, 10)) for p in (b, *ticks)], sign=True)
