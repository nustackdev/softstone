"""A purse with a slip behind it and a pocket at the right that runs out through the edge."""
from nuglyph.parts import *

LUCIDE = 'wallet'
CATEGORY = 'life'
TAGS = 'money, payment, billing, purse'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 6, 22.5, 21.5, .3, FIRM, 4, 4)),
        line((2.5, 9), (2.5, 3, 2.7), (18.5, 3, 1.6), (18.5, 7), ink=True),
        line((22.5, 10.8), (15.4, 10.8, 2.2), (15.4, 16.2, 2.2), (22.5, 16.2)),
    )
