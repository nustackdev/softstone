"""A flat card with its stripe and a short line for the number."""
from softstone_icons.parts import *

LUCIDE = 'credit-card'
CATEGORY = 'life'
TAGS = 'payment, billing, bank, checkout, debit'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.5, 4.5, 22.5, 19.5, 3, 3, 5, FIRM)),
        line((1.5, 10), (22.5, 10)),
        line((5.6, 14.8), (10.4, 14.8)),
    )
