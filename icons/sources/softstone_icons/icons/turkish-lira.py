"""A stem that swings up to the right at its foot, and two slanted bars."""
from softstone_icons.parts import *

LUCIDE = 'turkish-lira'
CATEGORY = 'life'
TAGS = 'try, turkey, money, currency, price'
STATUS = 'approved'


def draw():
    return Icon(
        line((9, 2), (9, 21, 0.8), (18.8, 21, (9, 8.4)), (18.8, 12.4)), line((4.6, 10.4), (15.4, 5)),
        line((4.6, 15.2), (15.4, 9.8)),
        sign=True,
    )
