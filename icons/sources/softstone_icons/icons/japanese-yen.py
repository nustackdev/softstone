"""A Y with two bars across its stem."""
from softstone_icons.parts import *

LUCIDE = 'japanese-yen'
CATEGORY = 'life'
TAGS = 'jpy, yuan, cny, japan, china, money, currency'
STATUS = 'approved'


def draw():
    return Icon(
        line((5.2, 2.8), (12, 11.4), (18.8, 2.8)), line((12, 11), (12, 21.8)), line((6, 12.8), (18, 12.8)),
        line((6, 17.2), (18, 17.2)),
        sign=True,
    )
