"""A slim neck on round shoulders, and a label that runs round the side."""
from softstone_icons.parts import *

LUCIDE = 'bottle-wine'
CATEGORY = 'life'
TAGS = 'drink, alcohol, bar, cellar, red'
STATUS = 'approved'


def draw():
    bottle = mirror([(5.8, 22.8, 3), (5.8, 10.4, (4, 3)), (9.2, 7.4, 2), (9.2, 1.2, 1)])
    return Icon(
        body(bottle),
        line((17.2, 12.6), (11, 12.6, 1), (11, 18.2, 1), (17.2, 18.2)),
    )
