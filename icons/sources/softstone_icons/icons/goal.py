"""A flag that stands in the middle of a flat green, seen from the side."""
from softstone_icons.parts import *

LUCIDE = 'goal'
CATEGORY = 'life'
TAGS = 'aim, milestone, objective, golf, flag'
STATUS = 'approved'


def draw():
    return Icon(
        body(round_form(12, 18.8, 10.8, 3.8)),
        over(line((11, 5), (11, 18.8))),
        body([(10, 1.2, 1.2), (21.6, 6, 2.6), (10, 10.8, 1.2)]),
    )
