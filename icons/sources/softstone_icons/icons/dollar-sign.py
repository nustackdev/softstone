"""The dollar of softstone display: its S, and the stem only above and below, so the bowls stay open."""
from softstone_icons.parts import *

LUCIDE = 'dollar-sign'
CATEGORY = 'life'
TAGS = 'money, currency, price, usd, payment'
STATUS = 'approved'


def draw():
    return Icon(
        line((17.6, 4.6), (6, 4.6, (5.6, 3.7)), (6, 12, (3.7, 5.6)), (18.2, 12, (6, 3.7)),
             (18.2, 19.4, (3.7, 6)), (5.4, 19.4)),
        line((12, 1.2), (12, 4.6)), line((12, 19.4), (12, 22.8)),
        sign=True,
    )
