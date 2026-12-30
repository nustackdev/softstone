"""An arch open at the lower right, two stems into its top, and a flat foot."""
from softstone_icons.parts import *

LUCIDE = 'georgian-lari'
CATEGORY = 'life'
TAGS = 'gel, georgia, money, currency, price'
STATUS = 'approved'


def draw():
    return Icon(
        line((19.4, 13.4), (19.4, 5.8, (7, 7)), (4.8, 5.8, (7, 7)), (4.8, 21, (6.6, 5.6)), (12.4, 21)),
        line((9.9, 2), (9.9, 12)), line((14.3, 2), (14.3, 12)), line((2.4, 21), (20.8, 21)),
        sign=True,
    )
