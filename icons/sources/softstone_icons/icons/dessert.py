"""A round pudding with icing that runs down and a cherry on top."""
from softstone_icons.parts import *

LUCIDE = 'dessert'
CATEGORY = 'life'
TAGS = 'food, pudding, sweet, icing, christmas'
STATUS = 'approved'


def draw():
    return Icon(
        body(box(1.4, 5.4, 22.6, 22.7, (10.6, 10.6), (10.6, 10.6), 5, 5)),
        line((2.2, 13.4), (5.6, 16.2, 2), (8.8, 12.6, 2), (12, 18, 2.2), (15.2, 12.6, 2), (18.4, 16.2, 2),
             (21.8, 13.4)),
        over(body(round_form(12, 4, 2.9))),
    )
