"""A P with two bars that run through its bowl and out on both sides."""
from softstone_icons.parts import *

LUCIDE = 'philippine-peso'
CATEGORY = 'life'
TAGS = 'php, philippines, money, currency, price'
STATUS = 'approved'


def draw():
    return Icon(
        line((7, 22), (7, 2.8, 0.8), (17.6, 2.8, (5, 5)), (17.6, 15.2, (5, 5)), (7, 15.2), heavy=2.4),
        line((3, 6.95), (21, 6.95), heavy=2.4), line((3, 11.05), (21, 11.05), heavy=2.4),
        sign=True,
    )
