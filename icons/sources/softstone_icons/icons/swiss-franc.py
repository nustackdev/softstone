"""An F with a bar across its foot."""
from softstone_icons.parts import *

LUCIDE = 'swiss-franc'
CATEGORY = 'life'
TAGS = 'chf, switzerland, money, currency, price'
STATUS = 'approved'


def draw():
    return Icon(
        line((9, 22), (9, 3, 0.8), (18.6, 3)), line((9, 9.8), (17, 9.8)), line((5, 16.4), (14.6, 16.4)),
        sign=True,
    )
