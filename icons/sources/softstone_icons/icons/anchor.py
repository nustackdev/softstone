"""A ring, a shaft with a stock, and one long swing that ends in two flukes."""
from softstone_icons.parts import *

LUCIDE = 'anchor'
CATEGORY = 'things'
TAGS = 'port, ship, harbour, marine'
STATUS = 'approved'


def draw():
    return Icon(
        line(*round_form(12, 4.5, 2.5), closed=True, heavy=2.2),
        line((12, 7), (12, 21.4), heavy=2.6),
        line((8, 11), (16, 11), heavy=2.6),
        line((6.4, 15.2), (2.2, 12.8, .8), (3.8, 21.6, (6, 7.4)), (20.2, 21.6, (7.4, 6)), (21.8, 12.8, .8),
             (17.6, 15.2), heavy=2.6),
        sign=True,
    )
