"""A round label with a V. A leaf grows from its right arm, over the edge."""
from softstone_icons.parts import *

LUCIDE = 'vegan'
CATEGORY = 'things'
TAGS = 'plant based, vegetarian, food, diet, leaf'
STATUS = 'approved'


def draw():
    return Icon(
        body(round_form(11.6, 12.4, 10.4)),
        line((6.4, 7.6), (11, 17.4, 1.2), (15.4, 8.4)),
        over(body([(14, 10, .6), (13.2, 2.2, (5.4, 5)), (22.9, 1, .9), (21.8, 10.4, (5.2, 5.6))])),
    )
