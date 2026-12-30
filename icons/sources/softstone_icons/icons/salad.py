"""A bowl with a leafy head and a tomato looking over its rim."""
from softstone_icons.parts import *

LUCIDE = 'salad'
CATEGORY = 'life'
TAGS = 'food, bowl, healthy, vegetables, vegetarian, lunch'
STATUS = 'approved'


def draw():
    return Icon(
        body(round_form(5.4, 9.6, 3.9)),
        over(body([(10.9, 14), (10.9, 6, (2.6, 1.8)), (13.4, 6, (.7, .9)), (13.4, 1.1, (2.4, 2.8)),
                   (19.2, 1.1, (2.8, 2.2)), (19.2, 4.8, (.9, .9)), (22.9, 4.8, (2.6, 2.8)), (22.9, 14)])),
        over(body(mirror([(4, 22.8, (7.6, 8.4)), (1.6, 11, 1.2)]))),
        line((5.8, 21.8), (18.2, 21.8), ink=True),
    )
