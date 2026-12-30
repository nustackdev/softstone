"""A fork with three tines and a knife."""
from softstone_icons.parts import *

LUCIDE = 'utensils'
CATEGORY = 'life'
TAGS = 'food, restaurant, eat, meal, dinner'
STATUS = 'approved'


def draw():
    return Icon(
        line((3, 1.6), (3, 10.4, 3.4), (11, 10.4, 3.4), (11, 1.6), heavy=2.4),
        line((7, 1.6), (7, 22.4), heavy=2.4),
        body([(21.5, 1.5, .8), (21.5, 15.6, .3), (15.1, 15.6, 1.6), (15.1, 1.5, (8, 5.4))]),
        line((20.5, 14.6), (20.5, 22.4), ink=True, filled=((20.3, 14.6), (20.3, 22.4)), heavy=2.4),
        sign=True,
    )
