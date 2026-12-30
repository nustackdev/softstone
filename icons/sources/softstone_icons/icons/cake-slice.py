"""A wedge of cake with two layers and a cherry on top."""
from softstone_icons.parts import *

LUCIDE = 'cake-slice'
CATEGORY = 'life'
TAGS = 'food, dessert, birthday, sweet, bakery, piece'
STATUS = 'approved'


def draw():
    return Icon(
        body([(1.6, 9.8, 2), (13.4, 2.4, 2.4), (22.4, 8.6, (5, 5)), (22.4, 22.4, 3), (1.6, 22.4, 3)]),
        line((1.6, 12.8), (17.4, 12.8)), line((1.6, 17.4), (17.4, 17.4)),
        over(body(round_form(6.8, 5, 2.9))),
    )
