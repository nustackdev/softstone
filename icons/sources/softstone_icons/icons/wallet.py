"""A purse with a slip behind it and a pocket at the right that runs out through the edge.
The two right corners are smaller than FIRM: the pocket and the slip need a straight edge."""
from softstone_icons.parts import *

LUCIDE = 'wallet'
CATEGORY = 'life'
TAGS = 'money, payment, billing, purse'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 6, 22.5, 21.5, .3, 2.4, 3.2, FIRM)),
        line((2.5, 9), (2.5, 3, 2.7), (17.6, 3, 1.6), (17.6, 7), ink=True),
        line((22.5, 10.9), (15.4, 10.9, 2), (15.4, 15.9, 2), (22.5, 15.9)),
    )
